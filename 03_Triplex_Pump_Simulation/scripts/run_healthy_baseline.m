function summary = run_healthy_baseline(cfg)
%RUN_HEALTHY_BASELINE Healthy run. Analysis is triplex_metrics (single path, v2).
%   Writes to cfg.out_dir: healthy_simout.mat, healthy_raw_signals.csv,
%   healthy_rev_table.csv, healthy_summary.csv or REJECTED_healthy_summary.csv.
%   UNTESTED in v2. Expect a first-run error; send the full red text back.

assertFilled(cfg, 'cfg');
if ~cfg.topology_confirmed
    error('Set cfg.topology_confirmed = true only after tracing the current sensor into the supply branch.');
end
% Resolve a relative out_dir against this function's folder so the run does not
% depend on MATLAB's current working directory.
if ~(startsWith(cfg.out_dir, '/') || (numel(cfg.out_dir) > 2 && cfg.out_dir(2) == ':'))
    cfg.out_dir = fullfile(fileparts(mfilename('fullpath')), cfg.out_dir);
end
if ~exist(cfg.out_dir, 'dir')
    mkdir(cfg.out_dir);
end

% 1. Project: not opened. The model loads directly; openProject fails on this
%    machine (forcesPS startup error). Make sure the archive folder is on the path.
mdl = cfg.model;
projRoot = fileparts(cfg.project_file);
if ~exist(projRoot, 'dir')
    error('Archive folder not found: %s', projRoot);
end
addpath(genpath(projRoot));

% 2. Archive defaults. The default config sets ReturnWorkspaceOutputs 'off' (config line 33),
%    which sends logs to the base workspace instead of the output object. Turn it back on.
mdl = cfg.model;
load_system(mdl);
sm_pump_triplex_config_model(mdl, 'default');
set_param(mdl, 'ReturnWorkspaceOutputs', 'on');
set_param([mdl '/Diagnostics'], 'popup_fault_diagnostics', 'Off');   % healthy energy run: diagnostics not needed
set_param(mdl, 'StopTime', num2str(cfg.stop_time_s));
if ~checkFaultsOff(mdl)
    error('Fault switches are not all Off after configuration.');
end

% 3. smiData: Multibody CAD solids need it. Run the imported data file if it is missing.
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

% Measured-data variables for the model's Compare block (from startup_sm_pump_triplex.m)
if ~evalin('base', 'exist(''pOutMeas_time'',''var'')')
    pmFile = fullfile(projRoot, 'Workflows', 'Param_Est', 'pOutMeas.mat');
    if ~isfile(pmFile)
        error('pOutMeas.mat not found: %s', pmFile);
    end
    evalin('base', sprintf('load(''%s''); end_index = find(pOutMeas_time==0.1); pOutMeas_time = pOutMeas_time(1:end_index); pOutMeas_data = pOutMeas_data(1:end_index);', pmFile));
end

% 4. Speed reference: the Motor Speed (RPM) constant under /Driver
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

% 5. Simulate with errors captured, then check the output
simOut = sim(mdl, 'CaptureErrors', 'on');
if ~isempty(simOut.ErrorMessage)
    error('Simulation failed: %s', simOut.ErrorMessage);
end
triplex_check_output(simOut, {'simlog_sm_pump_triplex', 'logsout_sm_pump_triplex'});

% 6. Save raw output before analysis
meta = struct('model', mdl, 'solver', get_param(mdl, 'Solver'), ...
              'stop_time_s', cfg.stop_time_s, 'matlab_version', version, ...
              'release_tag', cfg.release_tag, 'model_sha256', cfg.model_sha256, ...
              'ref_value_string', refValueStr, 'ref_rpm', ref_rpm, ...
              'run_time', char(datetime('now')));
save(fullfile(cfg.out_dir, 'healthy_simout.mat'), 'simOut', 'cfg', 'meta', '-v7.3');

% 7. Analyse with the single analysis path
m = triplex_metrics(simOut, cfg);
info = struct('label', 'H0', 'leak_factor', 0, 'leak_area_m2', NaN, 'fault_on', false, ...
              'ref_rpm', ref_rpm, 'ref_value_string', refValueStr);
summary = triplex_summary(m, info, cfg);

% 8. Export. A rejected run is written under a different name.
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
end

% ------------------------------------------------------------------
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
