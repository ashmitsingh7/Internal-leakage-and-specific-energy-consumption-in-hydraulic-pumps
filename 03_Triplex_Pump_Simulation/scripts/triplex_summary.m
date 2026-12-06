function s = triplex_summary(m, info, cfg)
%TRIPLEX_SUMMARY Flatten a triplex_metrics result into one fixed-field struct.
%   Every call returns the same field names, so results can be concatenated into a table.
%   info: label, leak_factor, leak_area_m2, fault_on, ref_rpm, ref_value_string
s = struct();
s.label            = info.label;
s.leak_factor      = info.leak_factor;
s.leak_area_m2     = info.leak_area_m2;
s.fault_on         = info.fault_on;
s.ref_rpm          = info.ref_rpm;
s.ref_value_string = info.ref_value_string;
s.release_tag      = cfg.release_tag;
s.model_sha256     = cfg.model_sha256;
s.stop_time_s      = cfg.stop_time_s;
s.accepted         = logical(pick(m, 'accepted', false));
s.case_A_ready     = logical(pick(m, 'case_A_ready', false));
s.drift_gate_evaluated = logical(pick(m, 'drift_gate_evaluated', false));
s.drift_gate_passed    = logical(pick(m, 'drift_gate_passed', false));
s.drift_gate_max_pct   = pick(m, 'drift_gate_max_pct', NaN);
s.drift_gate_first_rev = pick(m, 'drift_gate_first_rev', NaN);
s.drift_gate_last_rev  = pick(m, 'drift_gate_last_rev', NaN);
r = char(strjoin(string(pick(m, 'reasons', {})), '; ')); if isempty(r), r = 'none'; end; s.reject_reasons = r;
s.n_revs           = pick(m, 'n_revs', NaN);
s.n_settled_revs   = pick(m, 'n_settled_revs', NaN);
s.first_settled_rev= pick(m, 'first_settled_rev', NaN);
s.t_start_s        = pick(m, 't_start_s', NaN);
s.t_end_s          = pick(m, 't_end_s', NaN);
s.duration_s       = pick(m, 'duration_s', NaN);
s.E_e_J            = pick(m, 'E_e_J', NaN);
s.W_h_J            = pick(m, 'W_h_J', NaN);
s.V_m3             = pick(m, 'V_m3', NaN);
s.Pbar_e_W         = pick(m, 'Pbar_e_W', NaN);
s.Pbar_h_W         = pick(m, 'Pbar_h_W', NaN);
s.Qbar_m3s         = pick(m, 'Qbar_m3s', NaN);
s.SEC_V_kWh_m3     = pick(m, 'SEC_V_kWh_m3', NaN);
s.R_EH             = pick(m, 'R_EH', NaN);
s.energy_closure   = char(pick(m, 'energy_closure', 'not evaluated'));
s.pending          = char(strjoin(string(pick(m, 'pending', {})), ' | '));
end

function v = pick(m, name, default)
if isstruct(m) && isfield(m, name)
    v = m.(name);
else
    v = default;
end
end
