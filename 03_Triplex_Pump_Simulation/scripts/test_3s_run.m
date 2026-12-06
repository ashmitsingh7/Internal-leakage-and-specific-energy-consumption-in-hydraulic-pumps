% test_3s_run.m
simRoot = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(simRoot, 'parameters'), fullfile(simRoot, 'scripts'));
cfg = triplex_healthy_config();
cfg.stop_time_s = 3;
projRoot = fileparts(cfg.project_file);
addpath(genpath(projRoot));
load_system(cfg.model);
sm_pump_triplex_config_model(cfg.model, 'default');
set_param(cfg.model, 'ReturnWorkspaceOutputs', 'on');
set_param(cfg.model, 'SimscapeLogLimitData', 'off');
set_param([cfg.model '/Diagnostics'], 'popup_fault_diagnostics', 'Off');
set_param(cfg.model, 'StopTime', '3');
if ~evalin('base', 'exist(''smiData'',''var'')')
    run(fullfile(projRoot, 'CAD', 'Import', 'CAT_Pump_1051_DataFile_imported.m'));
end
if ~evalin('base', 'exist(''pOutMeas_time'',''var'')')
    load(fullfile(projRoot, 'Workflows', 'Param_Est', 'pOutMeas.mat'));
    end_idx = find(pOutMeas_time==0.1, 1);
    pOutMeas_time = pOutMeas_time(1:end_idx);
    pOutMeas_data = pOutMeas_data(1:end_idx);
end
tSim0 = tic;
simOut = sim(cfg.model, 'CaptureErrors', 'on');
fprintf('Sim time: %.2f s\n', toc(tSim0));
if ~isempty(simOut.ErrorMessage), error('sim failed: %s', simOut.ErrorMessage); end
m = triplex_metrics(simOut, cfg);
fprintf('Total revs: %d, first settled: %d, n_settled: %d\n', height(m.rev), m.first_settled_rev, m.n_settled_revs);
fprintf('accepted: %d, drift_gate_eval: %d, drift_gate_passed: %d, drift_max: %.4f%%\n', ...
    m.accepted, m.drift_gate_evaluated, m.drift_gate_passed, m.drift_gate_max_pct);
if m.drift_gate_evaluated
    fprintf('  drift first rev: %d, last rev: %d\n', m.drift_gate_first_rev, m.drift_gate_last_rev);
end
close_system(cfg.model, 0);
