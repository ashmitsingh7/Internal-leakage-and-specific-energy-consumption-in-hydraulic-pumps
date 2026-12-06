function cfg = triplex_healthy_config()
% VERIFIED: read from the 25.2.2.7 archive (config function, demo script, sweep script, XML).
% START VALUES: exploratory choices made for a first run. Change them after inspecting the plots.
% TOPOLOGY TRACED: DC Voltage Source -> Sensing Current -> Driver/Driver/Motor (Motor & Drive).

% Project and release
% NOTE FOR LAPTOP: change project_file to the local path of Triplex_Pump.prj
cfg.project_file = '/home/singh/Documents/Industrial_Pump_Energy_Degradation_Research/03_Triplex_Pump_Simulation/model/Triplex_Pump.prj';
cfg.release_tag  = '25.2.2.7';
cfg.model_sha256 = '180dd352d4c1fbcf70356503a66f45e9238b1d85ed1ef146efdbe9209da26f72';  % verified against model/sm_pump_triplex.slx and the 25.2.2.7 archive
cfg.model        = 'sm_pump_triplex';
cfg.driver_type  = 'Motor';        % VERIFIED: archive config default

% Electrical boundary
cfg.v_dc_source_V      = 24;       % VERIFIED in 23.2.2.6; re-check in 25.2.2.7
cfg.topology_confirmed = true;     % TRACED in the model: DC Voltage Source -> Sensing Current -> Dri
% Speed
cfg.ref_override      = '';                    % '' keeps the model's Motor Speed (RPM) value
cfg.reg_speed_signal  = 'wMotor_sim';          % VERIFIED logsout name, noise-free, rpm
cfg.reg_side_verified = false;                 % CONFIRM: true once the side of wMotor_sim is known
cfg.angle_speed_path = {'Pump', 'Crank_Bearing', 'Rz', 'w'};  % VERIFIED (demo script)
cfg.angle_speed_unit = 'rpm';

% Run
cfg.stop_time_s     = 1.5;       % VERIFIED archive default
cfg.start_speed_rpm = 50;        % START VALUE: crank rpm at which forward running begins

% Settling (start values; metric units)
cfg.settle_last_revs = 5;        % START VALUE
cfg.min_settled_revs = 10;       % START VALUE: must be >= settle_last_revs
cfg.settle_abs = struct('Q_m3s', 1e-5, 'dp_Pa', 1e4, 'P_e_W', 50, ...
    'crank_speed_rpm', 5, 'p_in_Pa', 5e3, 'p_out_Pa', 5e3);      % START VALUES
cfg.settle_rel = struct('Q_m3s', 0.02, 'dp_Pa', 0.02, 'P_e_W', 0.02, ...
    'crank_speed_rpm', 0.02, 'p_in_Pa', 0.02, 'p_out_Pa', 0.02); % START VALUES
cfg.speed_dev_tol_pct = 2;       % START VALUE: percent

% Leak sweep
cfg.leak_factors    = linspace(0, 0.036, 10);  % VERIFIED: archive sweep script, 25.2.2.7
cfg.consistency_tol = 1e-3;                     % START VALUE: level-0 vs healthy relative E_e

% Optional common comparison duration in seconds ([] disables)
cfg.T_common_s = [];
cfg.out_dir    = 'healthy_run';
% Case A acceptance (drift) gate
cfg.drift_tol_pct      = 0.5;   % percent, first-to-last 18-revolution windows
cfg.drift_window_revs  = 18;
end
