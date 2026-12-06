function summary = run_baseline_3s(cfg)
%RUN_BASELINE_3S Healthy baseline run with 3 s stop time, for convergence check.
%   Mirrors run_healthy_baseline, but uses a 3 s stop time and a separate output
%   directory so the 1.5 s baseline is not overwritten. Analysis is triplex_metrics.
%   Returns the triplex_summary struct.
if nargin < 1 || isempty(cfg)
    cfg = triplex_healthy_config();
end
cfg.stop_time_s = 3;
if ~isfield(cfg,'out_dir') || strcmp(cfg.out_dir,'healthy_run')
    cfg.out_dir = 'healthy_run_3s';
end
if ~(startsWith(cfg.out_dir, '/') || (numel(cfg.out_dir) > 2 && cfg.out_dir(2) == ':'))
    cfg.out_dir = fullfile(fileparts(mfilename('fullpath')), cfg.out_dir);
end

assertFilled(cfg, 'cfg');
if ~cfg.topology_confirmed
    error('Set cfg.topology_confirmed = true only after tracing the current sensor into the supply branch.');
end
if ~exist(cfg.out_dir, 'dir')
    mkdir(cfg.out_dir);
end

mdl = cfg.model;
projRoot = fileparts(cfg.project_file);
if ~exist(projRoot, 'dir')
    error('Archive folder not found: %s', projRoot);
end
addpath(genpath(projRoot));

mdl = cfg.model;
load_system(mdl);
sm_pump_triplex_config_model(mdl, 'default');
set_param(mdl, 'ReturnWorkspaceOutputs', 'on');
set_param([mdl '/Diagnostics'], 'popup_fault_diagnostics', 'Off');
set_param(mdl, 'StopTime', num2str(cfg.stop_time_s));
if ~checkFaultsOff(mdl)
    error('Fault switches are not all Off after configuration.');
end

if ~evalin('base', 'exist(''smiData'',''var'')')
    dataFile = fullfile(projRoot, 'CAD', 'Import', 'CAT_Pump_1051_DataFile_imported.m');
    if ~isfile(dataFile)
        error('Data file not found: %s', dataFile);
    end
    evalin('base', sprintf('run(''%s'');', dataFile));
end
if ~evalin('base', 'exist(''smiData'',''var'')')
    error('smiData is still not in the base workspace after running the data file.');
end

if ~evalin('base', 'exist(''pOutMeas_time'',''var'')')
    pmFile = fullfile(projRoot, 'Workflows', 'Param_Est', 'pOutMeas.mat');
    if ~isfile(pmFile)
        error('pOutMeas.mat not found: %s', pmFile);
    end
    evalin('base', sprintf('load(''%s''); end_index = find(pOutMeas_time==0.1); pOutMeas_time = pOutMeas_time(1:end_index); pOutMeas_data = pOutMeas_data(1:end_index);', pmFile));
end

refBlk = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', ...
                     'RegExp', 'on', 'Name', 'Motor\s+Speed\s+\(RPM\)');
refBlk = refBlk(contains(refBlk, [mdl '/Driver']));
if numel(refBlk) ~= 1
    error('Expected one Motor Speed (RPM) block under /Driver; found %d.', numel(refBlk));
end
refValueStr = get_param(refBlk{1}, 'Value');
if ~isempty(cfg.ref_override)
    set_param(refBlk{1}, 'Value', cfg.ref_override);
    refValueStr = cfg.ref_override;
end
ref_rpm = evalin('base', refValueStr);

simOut = sim(mdl, 'CaptureErrors', 'on');
if ~isempty(simOut.ErrorMessage)
    error('Simulation failed: %s', simOut.ErrorMessage);
end
triplex_check_output(simOut, {'simlog_sm_pump_triplex', 'logsout_sm_pump_triplex'});

meta = struct('model', mdl, 'solver', get_param(mdl, 'Solver'), ...
              'stop_time_s', cfg.stop_time_s, 'matlab_version', version, ...
              'release_tag', cfg.release_tag, 'model_sha256', cfg.model_sha256, ...
              'ref_value_string', refValueStr, 'ref_rpm', ref_rpm, ...
              'run_time', char(datetime('now')));
save(fullfile(cfg.out_dir, 'healthy_simout.mat'), 'simOut', 'cfg', 'meta', '-v7.3');

m = triplex_metrics(simOut, cfg);
info = struct('label', 'H0', 'leak_factor', 0, 'leak_area_m2', NaN, 'fault_on', false, ...
              'ref_rpm', ref_rpm, 'ref_value_string', refValueStr);
summary = triplex_summary(m, info, cfg);

if isfield(m, 'raw')
    writetable(m.raw, fullfile(cfg.out_dir, 'healthy_raw_signals.csv'));
end
if isfield(m, 'rev')
    writetable(m.rev, fullfile(cfg.out_dir, 'healthy_rev_table.csv'));
end
if summary.accepted
    fname = 'healthy_summary.csv';
    stale = 'REJECTED_healthy_summary.csv';
else
    fname = 'REJECTED_healthy_summary.csv';
    stale = 'healthy_summary.csv';
end
if exist(fullfile(cfg.out_dir, stale), 'file')
    delete(fullfile(cfg.out_dir, stale));
end
writetable(struct2table(summary), fullfile(cfg.out_dir, fname));
fprintf('%s written: accepted = %d. %s\n', fname, summary.accepted, summary.reject_reasons);

% local helpers
function ok = checkFaultsOff(mdl)
pumpPopups = {'leak_cyl1_popup', 'leak_cyl2_popup', 'leak_cyl3_popup', ...
              'block_in_cyl1_popup', 'block_in_cyl2_popup', 'block_in_cyl3_popup', ...
              'bearing_fault_popup'};
ok = true;
for k = 1:numel(pumpPopups)
    ok = ok && strcmpi(get_param([mdl '/Pump'], pumpPopups{k}), 'Off');
end
ok = ok && strcmpi(get_param([mdl '/Driver'], 'winding_fault_enable_P'), 'Off');
end

function assertFilled(s, prefix)
f = fieldnames(s);
for k = 1:numel(f)
    v = s.(f{k});
    if isstruct(v)
        assertFilled(v, [prefix '.' f{k}]);
    elseif ischar(v) && (startsWith(v, 'PENDING') || startsWith(v, 'SET'))
        error('%s.%s is not set (%s).', prefix, f{k}, v);
    end
end
end
end