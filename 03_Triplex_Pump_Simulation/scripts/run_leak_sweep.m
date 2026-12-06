function results = run_leak_sweep(cfg)
%RUN_LEAK_SWEEP Seal-leak sweep at unchanged command (Case A), analysed with triplex_metrics.
%   Requires an accepted healthy baseline with the same release. Level 0 is re-analysed and
%   compared with healthy_summary.csv. UNTESTED in v2.

if ~(startsWith(cfg.out_dir, '/') || (numel(cfg.out_dir) > 2 && cfg.out_dir(2) == ':'))
    cfg.out_dir = fullfile(fileparts(mfilename('fullpath')), cfg.out_dir);
end
healthyFile = fullfile(cfg.out_dir, 'healthy_summary.csv');
if ~isfile(healthyFile)
    error('No accepted healthy baseline (healthy_summary.csv). Run run_healthy_baseline first.');
end
H = readtable(healthyFile);
if ~ismember('case_A_ready', H.Properties.VariableNames)
    error('The healthy baseline predates the Case A drift gate; re-run run_healthy_baseline with the updated pipeline.');
end
if ~H.case_A_ready(1)
    if ismember('drift_gate_max_pct', H.Properties.VariableNames) && isfinite(H.drift_gate_max_pct(1))
        error('The healthy baseline is not Case A ready (drift gate max %.3g%%, limit %.3g%%). Fix the drift first.', ...
              H.drift_gate_max_pct(1), cfg.drift_tol_pct);
    else
        error('The healthy baseline is not Case A ready (drift gate not evaluated or failed). Fix the drift first.');
    end
end
if string(H.release_tag(1)) ~= string(cfg.release_tag)
    error('Release mismatch: healthy run %s, config %s.', string(H.release_tag(1)), cfg.release_tag);
end
ref_rpm = H.ref_rpm(1);
ref_str = char(string(H.ref_value_string(1)));

mdl = cfg.model;
load_system(mdl);
sm_pump_triplex_config_model(mdl, 'default');
if ~evalin('base', 'exist(''smiData'',''var'')')
    error('smiData is not in the base workspace. Run run_healthy_baseline first in this session.');
end
sm_pump_triplex_config_model(mdl, 'Seal Leak', 'On, Run Time', 1);   % archive sweep method
sm_pump_triplex_config_model(mdl, 'Vis', 'Off');
set_param(mdl, 'StopTime', num2str(cfg.stop_time_s));
warning('off', 'physmod:common:gl:sli:rtp:InvalidNonValueReference');
cleanupObj = onCleanup(@() restoreModel(mdl)); %#ok<NASGU>

maxA    = evalin('base', 'TRP_Par.Check_Valve.In.Max_Area');
factors = cfg.leak_factors(:);
areas   = max(factors * maxA, 1e-9);          % archive: area cannot be exactly zero

for i = 1:numel(areas)
    simIn(i) = Simulink.SimulationInput(mdl); %#ok<AGROW>
    simIn(i) = simIn(i).setVariable('leak_cyl_area_WKSP', areas(i));
    simIn(i) = simIn(i).setModelParameter('ReturnWorkspaceOutputs', 'on');
end
simOuts = sim(simIn, 'ShowProgress', 'off', 'UseFastRestart', 'on');

sweepDir = fullfile(cfg.out_dir, 'sweep');
if ~exist(sweepDir, 'dir')
    mkdir(sweepDir);
end
rows = cell(numel(areas), 1);
for i = 1:numel(areas)
    label = sprintf('L%02d', i - 1);
    info = struct('label', label, 'leak_factor', factors(i), 'leak_area_m2', areas(i), ...
                  'fault_on', factors(i) > 0, 'ref_rpm', ref_rpm, 'ref_value_string', ref_str);
    triplex_check_output(simOuts(i), {'simlog_sm_pump_triplex', 'logsout_sm_pump_triplex'});
    m = triplex_metrics(simOuts(i), cfg);
    rows{i} = triplex_summary(m, info, cfg);
    runDir = fullfile(sweepDir, label);
    if ~exist(runDir, 'dir')
        mkdir(runDir);
    end
    if isfield(m, 'raw')
        writetable(m.raw, fullfile(runDir, 'raw_signals.csv'));
    end
    if isfield(m, 'rev')
        writetable(m.rev, fullfile(runDir, 'rev_table.csv'));
    end
end
results = struct2table([rows{:}]);

relDiff = abs(results.E_e_J(1) - H.E_e_J(1)) / H.E_e_J(1);
fprintf('Consistency: level 0 vs healthy, relative E_e difference = %.3g\n', relDiff);
if relDiff > cfg.consistency_tol
    warning('Level 0 differs from the healthy baseline by more than cfg.consistency_tol.');
end

results.E_e_change_pct_vs_H0 = 100 * (results.E_e_J - results.E_e_J(1)) / results.E_e_J(1);
results.comparison_note = repmat({'unchanged command: not equal service'}, height(results), 1);
writetable(results, fullfile(cfg.out_dir, 'leak_sweep_summary.csv'));
fprintf('Sweep written: %d levels, %d accepted.\n', height(results), sum(results.accepted));
end

function restoreModel(mdl)
try
    sm_pump_triplex_config_model(mdl, 'Seal Leak', 'Off', 1);
    sm_pump_triplex_config_model(mdl, 'Vis', 'On');
catch
end
warning('on', 'physmod:common:gl:sli:rtp:InvalidNonValueReference');
end
