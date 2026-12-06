% AUDIT_BASELINE Audit script for Triplex Pump Seal-Leak Study
% Checks model parameters, sensor reference, controller, logging, and baseline convergence.

fprintf('=================================================================\n');
fprintf('TRIPLEX PUMP SEAL-LEAK STUDY: COMPREHENSIVE BASELINE AUDIT\n');
fprintf('=================================================================\n\n');

root = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root, 'parameters'), fullfile(root, 'scripts'));
cfg = triplex_healthy_config();
projRoot = fileparts(cfg.project_file);
addpath(genpath(projRoot));

mdl = cfg.model;
load_system(mdl);
sm_pump_triplex_config_model(mdl, 'default');

%% 1. Model Configuration & Parameters
fprintf('1. MODEL CONFIGURATION & SIMSCAPE LOGGING PARAMETERS:\n');
fprintf('  SimscapeLogType:            %s\n', safeGet(mdl, 'SimscapeLogType'));
fprintf('  SimscapeLogLimitData:       %s\n', safeGet(mdl, 'SimscapeLogLimitData'));
fprintf('  SimscapeLogMaxRows:         %s\n', safeGet(mdl, 'SimscapeLogMaxRows'));
fprintf('  SimscapeLogDecimation:      %s\n', safeGet(mdl, 'SimscapeLogDecimation'));
fprintf('  ReturnWorkspaceOutputs:     %s\n', safeGet(mdl, 'ReturnWorkspaceOutputs'));
fprintf('  Solver:                     %s\n', safeGet(mdl, 'Solver'));
fprintf('  RelTol:                     %s\n', safeGet(mdl, 'RelTol'));
fprintf('  StopTime:                   %s\n\n', safeGet(mdl, 'StopTime'));

%% 2. DC Voltage Source Block Audit
fprintf('2. ELECTRICAL SOURCE AUDIT:\n');
dcBlks = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'RegExp', 'on', 'Name', '.*DC.*Voltage.*');
for i = 1:numel(dcBlks)
    fprintf('  Block: %s\n', dcBlks{i});
    try
        v_val = get_param(dcBlks{i}, 'Voltage');
        v_unit = get_param(dcBlks{i}, 'DC_unit');
        fprintf('    Voltage: %s %s\n', v_val, v_unit);
    catch me
        fprintf('    (Could not read Voltage: %s)\n', me.message);
    end
end
fprintf('\n');

%% 3. Pressure Sensor Reference Audit (Gauge vs Absolute)
fprintf('3. PRESSURE SENSOR REFERENCE AUDIT:\n');
pSensors = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'BlockType', 'SimscapeBlock', 'RegExp', 'on', 'Name', 'Pressure_Sensor');
for i = 1:numel(pSensors)
    fprintf('  Block: %s\n', pSensors{i});
    dlgParams = get_param(pSensors{i}, 'DialogParameters');
    if isstruct(dlgParams)
        fn = fieldnames(dlgParams);
        for k = 1:numel(fn)
            try
                val = get_param(pSensors{i}, fn{k});
                if contains(lower(fn{k}), 'press') || contains(lower(fn{k}), 'ref') || contains(lower(fn{k}), 'type')
                    fprintf('    %s = %s\n', fn{k}, string(val));
                end
            catch
            end
        end
    end
end
fprintf('\n');

%% 4. Controller & Gearing Audit
fprintf('4. CONTROLLER & GEARING AUDIT:\n');
if evalin('base', 'exist(''TRP_Par'',''var'')')
    if isfield(TRP_Par, 'Motor') && isfield(TRP_Par.Motor, 'Gear')
        fprintf('  TRP_Par.Motor.Gear.ratio: %g\n', TRP_Par.Motor.Gear.ratio);
    end
    if isfield(TRP_Par, 'Spec') && isfield(TRP_Par.Spec, 'target_spd')
        fprintf('  TRP_Par.Spec.target_spd:  %g rpm\n', TRP_Par.Spec.target_spd);
    end
end

refBlk = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'RegExp', 'on', 'Name', 'Motor\s+Speed\s+\(RPM\)');
for i = 1:numel(refBlk)
    fprintf('  Reference block: %s\n', refBlk{i});
    fprintf('    Value: %s\n', get_param(refBlk{i}, 'Value'));
end

piBlk = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'RegExp', 'on', 'Name', 'Speed Controller');
for i = 1:numel(piBlk)
    fprintf('  Speed Controller block: %s\n', piBlk{i});
    kpBlk = find_system(piBlk{i}, 'Name', 'Kp');
    kiBlk = find_system(piBlk{i}, 'Name', 'Ki');
    satBlk = find_system(piBlk{i}, 'RegExp', 'on', 'Name', 'Torque.*Limits');
    if ~isempty(kpBlk), fprintf('    Kp Gain: %s\n', get_param(kpBlk{1}, 'Gain')); end
    if ~isempty(kiBlk), fprintf('    Ki Gain: %s\n', get_param(kiBlk{1}, 'Gain')); end
    if ~isempty(satBlk)
        fprintf('    UpperLimit: %s, LowerLimit: %s\n', get_param(satBlk{1}, 'UpperLimit'), get_param(satBlk{1}, 'LowerLimit'));
    end
end
fprintf('\n');

%% 5. Evaluate Existing Baselines (1.5s vs 3.0s)
fprintf('5. CONVERGENCE CHECK (1.5s vs 3.0s):\n');
f1 = fullfile(root, 'matlab', 'healthy_run', 'healthy_summary.csv');
f3 = fullfile(root, 'matlab', 'healthy_run_3s', 'healthy_summary.csv');
if isfile(f1) && isfile(f3)
    s1 = readtable(f1);
    s3 = readtable(f3);
    fprintf('  1.5s Healthy Run: Duration = %.3f s, Settled Revs = %d, R_EH = %.6f, SEC_V = %.6f kWh/m^3\n', ...
        s1.duration_s(1), s1.n_revs(1), s1.R_EH(1), s1.SEC_V_kWh_m3(1));
    fprintf('  3.0s Healthy Run: Duration = %.3f s, Settled Revs = %d, R_EH = %.6f, SEC_V = %.6f kWh/m^3\n', ...
        s3.duration_s(1), s3.n_revs(1), s3.R_EH(1), s3.SEC_V_kWh_m3(1));
    
    d_REH = 100 * abs(s3.R_EH(1) - s1.R_EH(1)) / s1.R_EH(1);
    d_SEC = 100 * abs(s3.SEC_V_kWh_m3(1) - s1.SEC_V_kWh_m3(1)) / s1.SEC_V_kWh_m3(1);
    d_Pe  = 100 * abs(s3.Pbar_e_W(1) - s1.Pbar_e_W(1)) / s1.Pbar_e_W(1);
    d_Ph  = 100 * abs(s3.Pbar_h_W(1) - s1.Pbar_h_W(1)) / s1.Pbar_h_W(1);
    d_Q   = 100 * abs(s3.Qbar_m3s(1) - s1.Qbar_m3s(1)) / s1.Qbar_m3s(1);
    
    fprintf('  Delta R_EH:   %.4f %% (Criterion: < 0.5%%) -> %s\n', d_REH, ternary(d_REH < 0.5, 'PASS', 'FAIL'));
    fprintf('  Delta SEC_V:  %.4f %% (Criterion: < 0.5%%) -> %s\n', d_SEC, ternary(d_SEC < 0.5, 'PASS', 'FAIL'));
    fprintf('  Delta Pbar_e: %.4f %%\n', d_Pe);
    fprintf('  Delta Pbar_h: %.4f %%\n', d_Ph);
    fprintf('  Delta Qbar:   %.4f %%\n', d_Q);
end
fprintf('\n');

close_system(mdl, 0);

function s = ternary(c, a, b)
if c, s = a; else, s = b; end
end

function val = safeGet(mdl, p)
try
    val = char(string(get_param(mdl, p)));
catch
    val = '(not set)';
end
end
