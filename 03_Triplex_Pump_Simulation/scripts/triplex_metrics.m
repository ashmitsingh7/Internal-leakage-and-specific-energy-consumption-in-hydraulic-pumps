function m = triplex_metrics(simOut, cfg)
%TRIPLEX_METRICS Settling, complete-revolution window and energy metrics.
%   P_e = v_dc_source_V * I_branch;  W_h = integral(dp*Q_u dt), dp = p_out - p_in
%   V = integral(Q_u dt);  SEC_V = E_e/(3.6e6*V) [kWh/m^3];  R_EH = E_e/W_h
%   Window = whole crank revolutions inside the settled region.
%   Energy closure is NOT evaluated (losses are not logged).
tol = struct('rel',0.02,'abs_Q',1e-6,'abs_dp',2e3,'abs_Pe',5,'abs_rpm',5);
if isfield(cfg,'settle_tol') && isstruct(cfg.settle_tol)
    f = fieldnames(cfg.settle_tol);
    for i = 1:numel(f), tol.(f{i}) = cfg.settle_tol.(f{i}); end
end
nLast = getcfg(cfg,'settle_last_revs',5);
nMin  = getcfg(cfg,'min_settled_revs',10);
vdc   = getcfg(cfg,'v_dc_source_V',24);
triplex_check_output(simOut,{'simlog_sm_pump_triplex'});
L = simOut.simlog_sm_pump_triplex;
[tQ,Q,uQ]   = triplex_series(L,{'Sensing_pq_Out','Flow_Rate_Sensor','V'},'m^3/s');
[tP,pO,uP]  = triplex_series(L,{'Sensing_pq_Out','Pressure_Sensor','P'},'Pa');
[tI,pI]     = triplex_series(L,{'Sensing_pq_In','Pressure_Sensor','P'},'Pa');
[tC,I,uI]   = triplex_series(L,{'Sensing_Current','Current_Sensor','I'},'A');
[tW,w,uW]   = triplex_series(L,{'Pump','Crank_Bearing','Rz','w'},'rpm');
t   = tQ;
pO  = resamp(tP,pO,t);
pI  = resamp(tI,pI,t);
I   = resamp(tC,I ,t);
w   = resamp(tW,w ,t);
% uniform grid so per-revolution sample means are time-weighted
dtU = getcfg(cfg,'analysis_dt_s',2e-5);
tU  = (t(1):dtU:t(end))';
Q = resamp(t,Q,tU); pO = resamp(t,pO,tU); pI = resamp(t,pI,tU);
I = resamp(t,I,tU); w = resamp(t,w,tU); t = tU;
dp  = pO - pI;
Pe  = vdc .* I;
Ph  = dp .* Q;
m = struct();
m.raw = table(t,Q,pO,pI,I,Pe,dp,w,'VariableNames',{'time_s','Q_m3s','p_out_Pa','p_in_Pa','i_A','P_e_W','dp_Pa','crank_rpm'});
m.native_units = struct('flow',uQ,'pressure',uP,'current',uI,'crank_speed',uW);
m.pending = {'24 V source in 25.2.2.7 unconfirmed', ...
    'wMotor_sim motor/crank side unconfirmed', ...
    'p_in and p_out assumed same pressure reference (gauge vs absolute) - check', ...
    'results on R2026b vs R2025b unverified'};
m.energy_closure = 'not evaluated';
m.accepted = false; m.reasons = {};
ang = cumtrapz(t, w*360/60);
nRevTot = floor(ang(end)/360);
if nRevTot < 2
    m.reasons{end+1} = sprintf('only %d complete revolutions logged',nRevTot);
    return
end
[angU, iu] = unique(ang);
tb = interp1(angU, t(iu), (0:nRevTot)*360);
revQ = zeros(nRevTot,1); revdp = revQ; revPe = revQ; revW = revQ;
for k = 1:nRevTot
    idx = t>=tb(k) & t<=tb(k+1);
    revQ(k)=mean(Q(idx)); revdp(k)=mean(dp(idx));
    revPe(k)=mean(Pe(idx)); revW(k)=mean(w(idx));
end
m.rev = table((1:nRevTot)',tb(1:end-1)',tb(2:end)',revQ,revdp,revPe,revW, ...
    'VariableNames',{'rev','t0','t1','Q_m3s','dp_Pa','Pe_W','rpm'});
nL = min(nLast,nRevTot);
ref = [mean(revQ(end-nL+1:end)) mean(revdp(end-nL+1:end)) ...
    mean(revPe(end-nL+1:end)) mean(revW(end-nL+1:end))];
A   = [revQ revdp revPe revW];
absT = [tol.abs_Q tol.abs_dp tol.abs_Pe tol.abs_rpm];
thr = max(absT, tol.rel*abs(ref));
ok  = all(abs(A - ref) <= thr, 2);
last_bad = find(~ok,1,'last');
if isempty(last_bad), s = 1; else, s = last_bad+1; end
if s > nRevTot
    m.reasons{end+1} = 'no settled revolutions'; return
end
nSet = nRevTot - s + 1;
m.n_settled_revs = nSet; m.first_settled_rev = s;
if nSet < nMin
    m.reasons{end+1} = sprintf('settled revs %d < min_settled_revs %d',nSet,nMin);
end
t0 = tb(s); t1 = tb(end);
idx = t>=t0 & t<=t1;
tw = t(idx);
m.t_start_s = t0; m.t_end_s = t1; m.duration_s = t1-t0;
m.n_revs = nSet;
m.E_e_J  = trapz(tw, Pe(idx));
m.W_h_J  = trapz(tw, Ph(idx));
m.V_m3   = trapz(tw, Q(idx));
m.Pbar_e_W = m.E_e_J/m.duration_s;
m.Pbar_h_W = m.W_h_J/m.duration_s;
m.Qbar_m3s = m.V_m3/m.duration_s;
m.SEC_V_kWh_m3 = m.E_e_J/(3.6e6*m.V_m3);
m.R_EH = m.E_e_J/m.W_h_J;
% Drift gate (Case A acceptance): first-to-last 18-revolution windows must agree
% within cfg.drift_tol_pct percent (default 0.5). This is independent of the
% settling heuristic above; triplex_metrics settling alone is NOT the gate.
driftWindow = getcfg(cfg, 'drift_window_revs', 18);
driftTol    = getcfg(cfg, 'drift_tol_pct', 0.5);
m.drift_gate_evaluated = false;
m.drift_gate_passed    = false;
m.drift_gate_max_pct   = NaN;
m.drift_gate_first_rev = NaN;
m.drift_gate_last_rev  = NaN;
m.case_A_ready         = false;
if nRevTot >= 2*driftWindow && s + (2*driftWindow - 1) <= nRevTot
    iFirst0 = s;
    iFirst1 = s + driftWindow - 1;
    iLast0  = nRevTot - driftWindow + 1;
    iLast1  = nRevTot;
    t0a = tb(iFirst0); t1a = tb(iFirst1+1);
    t0b = tb(iLast0);  t1b = tb(iLast1+1);
    idxA = t >= t0a & t <= t1a;
    idxB = t >= t0b & t <= t1b;
    durA = t1a - t0a; durB = t1b - t0b;
    if durA > 0 && durB > 0
        m.drift_gate_evaluated = true;
        m.drift_gate_first_rev = iFirst0;
        m.drift_gate_last_rev  = iLast0;
        EA = trapz(t(idxA), Pe(idxA)); EB = trapz(t(idxB), Pe(idxB));
        WA = trapz(t(idxA), Ph(idxA)); WB = trapz(t(idxB), Ph(idxB));
        VA = trapz(t(idxA), Q(idxA));  VB = trapz(t(idxB), Q(idxB));
        PhA = WA/durA; PhB = WB/durB;
        rpmA = trapz(t(idxA), w(idxA))/durA; rpmB = trapz(t(idxB), w(idxB))/durB;
        dpA = trapz(t(idxA), dp(idxA))/durA; dpB = trapz(t(idxB), dp(idxB))/durB;
        SECA = EA/(3.6e6*VA); SECB = EB/(3.6e6*VB);
        REHA = EA/WA; REHB = EB/WB;
        pcts = [100*(rpmB/rpmA-1), 100*(EB/EA* (durA/durB) -1) ...
                100*(PhB/PhA-1), 100*(VB/VA*(durA/durB)-1) ...
                100*(REHB/REHA-1), 100*(SECB/SECA-1), 100*(dpB/dpA-1)];
        % electrical power drift = mean Pe drift = (EB/durB)/(EA/durA)-1
        pcts(2) = 100*((EB/durB)/(EA/durA)-1);
        pcts(4) = 100*((VB/durB)/(VA/durA)-1);
        m.drift_gate_max_pct = max(abs(pcts));
        m.drift_gate_passed = m.drift_gate_max_pct < driftTol;
        m.case_A_ready = m.drift_gate_passed;
    end
end

m.accepted = isempty(m.reasons);
end
function yq = resamp(tsrc, ysrc, tq)
[tu, iu] = unique(tsrc);
yq = interp1(tu, ysrc(iu), tq, 'linear', 'extrap');
end
function v = getcfg(cfg,name,default)
if isfield(cfg,name), v = cfg.(name); else, v = default; end
end
