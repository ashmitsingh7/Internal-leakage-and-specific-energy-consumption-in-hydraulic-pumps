function out = run_solver_30s(tag, relTol, absTol, maxStep)
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
simRoot=fullfile(root,'03_Triplex_Pump_Simulation');
archiveRoot=fullfile(root,'99_Archive','historical_results');
addpath(fullfile(simRoot,'parameters'), fullfile(simRoot,'scripts'));
cfg=triplex_healthy_config();
cfg.stop_time_s=30;
cfg.ref_override='TRP_Par.Spec.target_spd';
cfg.analysis_dt_s=1e-4;
cfg.out_dir=fullfile(archiveRoot,'healthy_baseline_drift_resolution','runs',tag);
projRoot=fileparts(cfg.project_file);
addpath(genpath(projRoot));
mdl=cfg.model;
load_system(mdl);
sm_pump_triplex_config_model(mdl,'default');
set_param(mdl,'ReturnWorkspaceOutputs','on');
set_param([mdl '/Diagnostics'],'popup_fault_diagnostics','Off');
set_param(mdl,'StopTime','30');
set_param(mdl,'SimscapeLogLimitData','off');
set_param(mdl,'RelTol',relTol);
set_param(mdl,'AbsTol',absTol);
if ~isempty(maxStep), set_param(mdl,'MaxStep',maxStep); end
if ~evalin('base','exist(''smiData'',''var'')')
    dataFile=fullfile(projRoot,'CAD','Import','CAT_Pump_1051_DataFile_imported.m');
    evalin('base',sprintf('run(''%s'');',dataFile));
end
if ~evalin('base','exist(''pOutMeas_time'',''var'')')
    pmFile=fullfile(projRoot,'Workflows','Param_Est','pOutMeas.mat');
    evalin('base',sprintf('load(''%s'');',pmFile));
    evalin('base','end_index=find(pOutMeas_time==0.1,1); pOutMeas_time=pOutMeas_time(1:end_index); pOutMeas_data=pOutMeas_data(1:end_index);');
end
refBlk=find_system(mdl,'LookUnderMasks','all','FollowLinks','on','RegExp','on','Name','Motor\s+Speed\s+\(RPM\)');
refBlk=refBlk(contains(refBlk,[mdl '/Driver']));
set_param(refBlk{1},'Value',cfg.ref_override);
ref_rpm=evalin('base',cfg.ref_override);
simOut=sim(mdl,'CaptureErrors','on');
if ~isempty(simOut.ErrorMessage), error('sim failed: %s',simOut.ErrorMessage); end
triplex_check_output(simOut,{'simlog_sm_pump_triplex'});
m=triplex_metrics(simOut,cfg);
info=struct('label',tag,'leak_factor',0,'leak_area_m2',NaN,'fault_on',false,'ref_rpm',ref_rpm,'ref_value_string',cfg.ref_override);
summary=triplex_summary(m,info,cfg);
if ~exist(cfg.out_dir,'dir'), mkdir(cfg.out_dir); end
save(fullfile(cfg.out_dir,'derived.mat'),'cfg','m','summary','-v7.3');
writetable(m.rev,fullfile(cfg.out_dir,'rev_table.csv'));
writetable(struct2table(summary),fullfile(cfg.out_dir,'summary.csv'));
fprintf('%s: accepted=%d case_A_ready=%d drift_max=%.4f%% n_total=%d first_settled=%d n_settled=%d\n', tag, summary.accepted, summary.case_A_ready, summary.drift_gate_max_pct, height(m.rev), m.first_settled_rev, m.n_settled_revs);
out=summary;
close_system(mdl,0);
end
