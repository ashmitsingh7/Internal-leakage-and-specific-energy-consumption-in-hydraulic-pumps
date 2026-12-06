% print_drift_breakdown.m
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
simOut = sim(cfg.model, 'CaptureErrors', 'on');
L = simOut.simlog_sm_pump_triplex;
[tQ,Q] = triplex_series(L,{'Sensing_pq_Out','Flow_Rate_Sensor','V'},'m^3/s');
[tP,pO] = triplex_series(L,{'Sensing_pq_Out','Pressure_Sensor','P'},'Pa');
[tI,pI] = triplex_series(L,{'Sensing_pq_In','Pressure_Sensor','P'},'Pa');
[tC,I] = triplex_series(L,{'Sensing_Current','Current_Sensor','I'},'A');
[tW,w] = triplex_series(L,{'Pump','Crank_Bearing','Rz','w'},'rpm');
t = tQ;
pO = interp1(tP,pO,t); pI = interp1(tI,pI,t); I = interp1(tC,I,t); w = interp1(tW,w,t);
dtU = 1e-4; tU = (t(1):dtU:t(end))';
Q = interp1(t,Q,tU); pO = interp1(t,pO,tU); pI = interp1(t,pI,tU);
I = interp1(t,I,tU); w = interp1(t,w,tU); t = tU;
dp = pO - pI; Pe = 24 * I; Ph = dp .* Q;
ang = cumtrapz(t, w*360/60); nRevTot = floor(ang(end)/360);
[angU, iu] = unique(ang); tb = interp1(angU, t(iu), (0:nRevTot)*360);

% Windows: first 18 settled (revs 5 to 22), last 18 (revs 29 to 46)
iA0 = 5; iA1 = 22; iB0 = 29; iB1 = 46;
tA0 = tb(iA0); tA1 = tb(iA1+1); durA = tA1 - tA0;
tB0 = tb(iB0); tB1 = tb(iB1+1); durB = tB1 - tB0;
idxA = t >= tA0 & t <= tA1; idxB = t >= tB0 & t <= tB1;
EA = trapz(t(idxA), Pe(idxA)); EB = trapz(t(idxB), Pe(idxB));
WA = trapz(t(idxA), Ph(idxA)); WB = trapz(t(idxB), Ph(idxB));
VA = trapz(t(idxA), Q(idxA));  VB = trapz(t(idxB), Q(idxB));
rpmA = trapz(t(idxA), w(idxA))/durA; rpmB = trapz(t(idxB), w(idxB))/durB;
dpA = trapz(t(idxA), dp(idxA))/durA; dpB = trapz(t(idxB), dp(idxB))/durB;
PeA = EA/durA; PeB = EB/durB;
PhA = WA/durA; PhB = WB/durB;
QA = VA/durA;  QB = VB/durB;
REHA = EA/WA; REHB = EB/WB;
SECA = EA/(3.6e6*VA); SECB = EB/(3.6e6*VB);

fprintf('=================================================================\n');
fprintf('Window A (Revs 5-22, t=[%.3f, %.3f] s):\n', tA0, tA1);
fprintf('  rpm=%.3f, Pe=%.2f W, Ph=%.2f W, Q=%.6e m^3/s, dp=%.0f Pa\n', rpmA, PeA, PhA, QA, dpA);
fprintf('  R_EH=%.6f, SEC_V=%.6f kWh/m^3\n\n', REHA, SECA);
fprintf('Window B (Revs 29-46, t=[%.3f, %.3f] s):\n', tB0, tB1);
fprintf('  rpm=%.3f, Pe=%.2f W, Ph=%.2f W, Q=%.6e m^3/s, dp=%.0f Pa\n', rpmB, PeB, PhB, QB, dpB);
fprintf('  R_EH=%.6f, SEC_V=%.6f kWh/m^3\n\n', REHB, SECB);
fprintf('PERCENTAGE CHANGES (Window B vs Window A across 3s run):\n');
fprintf('  rpm drift:   %+0.4f %%\n', 100*(rpmB/rpmA - 1));
fprintf('  Pe drift:    %+0.4f %%\n', 100*(PeB/PeA - 1));
fprintf('  Ph drift:    %+0.4f %%\n', 100*(PhB/PhA - 1));
fprintf('  Q drift:     %+0.4f %%\n', 100*(QB/QA - 1));
fprintf('  dp drift:    %+0.4f %%\n', 100*(dpB/dpA - 1));
fprintf('  R_EH drift:  %+0.4f %%\n', 100*(REHB/REHA - 1));
fprintf('  SEC_V drift: %+0.4f %%\n', 100*(SECB/SECA - 1));
fprintf('=================================================================\n');
close_system(cfg.model, 0);
