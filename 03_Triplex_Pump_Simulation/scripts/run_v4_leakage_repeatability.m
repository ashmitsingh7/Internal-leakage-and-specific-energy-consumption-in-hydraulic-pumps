function run_v4_leakage_repeatability(configName,levelName,levelFactor,runNumber)
% V4 controlled seal-leakage runs. No Fast Restart and no state reuse.
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
simRoot=fullfile(root,'03_Triplex_Pump_Simulation');
archiveRoot=fullfile(root,'99_Archive','historical_results');
addpath(fullfile(simRoot,'parameters'), fullfile(simRoot,'scripts'));
projRoot=fullfile(simRoot,'model');
addpath(genpath(projRoot));

paramFile=fullfile(projRoot,'Scripts_Data','sm_pump_triplex_param.m');
if ~isfile(paramFile), error('Parameter script not found: %s',paramFile); end
run(paramFile);

cfg=triplex_healthy_config();
cfg.stop_time_s=30;
cfg.analysis_dt_s=2e-5;
cfg.drift_window_revs=18;


if strcmpi(levelName,'healthy')
    area=1e-9;
else
    area=max(levelFactor*TRP_Par.Check_Valve.In.Max_Area,1e-9);
end

outDir=fullfile(archiveRoot,'cat1051_validation','phase_v4','simulation_outputs',configName,levelName,sprintf('run_%02d',runNumber));
if exist(outDir,'dir'), error('Refusing to overwrite existing V4 output directory: %s',outDir); end
mkdir(outDir);

mdl=cfg.model;
loaded=false;
try
    diary(fullfile(outDir,'console.txt'));
    load_system(mdl); loaded=true;
    sm_pump_triplex_config_model(mdl,'default');
    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',1);
    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',2);
    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',3);
    set_param(mdl,'ReturnWorkspaceOutputs','on');
    set_param(mdl,'FastRestart','off');
    set_param(mdl,'StopTime','30');
    set_param(mdl,'RelTol','1e-3');
    set_param(mdl,'MaxStep','auto');
    set_param(mdl,'AbsTol','auto');
    set_param(mdl,'SimscapeLogLimitData','off');
    set_param([mdl '/Diagnostics'],'popup_fault_diagnostics','Off');

    motor=[mdl '/Driver/Driver/Motor/Motor'];
    integ=[mdl '/Driver/Driver/Motor/Speed Controller/Integrator'];
    set_param(motor,'speed0','0');
    set_param(integ,'InitialCondition','0');

    refBlk=find_system(mdl,'LookUnderMasks','all','FollowLinks','on','RegExp','on','Name','Motor\s+Speed\s+\(RPM\)');
    refBlk=refBlk(contains(refBlk,[mdl '/Driver']));
    if numel(refBlk)~=1, error('Expected one Motor Speed (RPM) block; found %d.',numel(refBlk)); end
    if strcmpi(configName,'A')
        set_param(refBlk{1},'Value','TRP_Par.Spec.target_spd');
        refExpression='TRP_Par.Spec.target_spd';
        refRpm=958;
    elseif strcmpi(configName,'B')
        set_param(refBlk{1},'Value','TRP_Par.Spec.target_spd*1.0731');
        refExpression='TRP_Par.Spec.target_spd*1.0731';
        refRpm=1028.0298;
    else
        error('Unknown configuration: %s',configName);
    end

    if ~strcmpi(levelName,'healthy')
        sm_pump_triplex_config_model(mdl,'Seal Leak','On, Run Time',1);
        assignin('base','leak_cyl_area_WKSP',area);
    end

    if ~evalin('base','exist(''smiData'',''var'')')
        dataFile=fullfile(projRoot,'CAD','Import','CAT_Pump_1051_DataFile_imported.m');
        evalin('base',sprintf('run(''%s'');',dataFile));
    end
    if ~evalin('base','exist(''pOutMeas_time'',''var'')')
        pmFile=fullfile(projRoot,'Workflows','Param_Est','pOutMeas.mat');
        evalin('base',sprintf('load(''%s'');',pmFile));
        evalin('base','end_index=find(pOutMeas_time==0.1,1); pOutMeas_time=pOutMeas_time(1:end_index); pOutMeas_data=pOutMeas_data(1:end_index);');
    end

    base=[mdl '/Driver/Driver/Motor'];
    ctrl=[base '/Speed Controller'];
    markOutput([base '/Motor Speed (RPM)'],'ctrl_ref_rpm',1);
    markOutput([base '/Sensing Pump Speed'],'pump_measured_rpm',2);
    markOutput([ctrl '/Lowpass Filter'],'pump_filtered_rpm',1);
    markOutput([ctrl '/Sum'],'pi_error_rpm',1);
    markOutput([ctrl '/Kp'],'p_contribution_nm',1);
    markOutput([ctrl '/Integrator'],'i_contribution_nm',1);
    markOutput([ctrl '/Sum1'],'torque_raw_nm',1);
    markOutput([ctrl '/Torque Limits'],'torque_limited_nm',1);
    set_param(mdl,'SignalLogging','on','SignalLoggingName','logsout_sm_pump_triplex');

    simOut=sim(mdl,'CaptureErrors','on');
    if ~isempty(simOut.ErrorMessage), error('Simulation failed: %s',simOut.ErrorMessage); end
    triplex_check_output(simOut,{'simlog_sm_pump_triplex','logsout_sm_pump_triplex'});

    meta=struct('configuration',upper(configName),'level',levelName,'leak_factor',levelFactor, ...
        'leak_area_m2',area,'run_number',runNumber,'model',mdl, ...
        'model_sha256','180dd352d4c1fbcf70356503a66f45e9238b1d85ed1ef146efdbe9209da26f72', ...
        'parameter_script_sha256','8d3a7d280c783255eeb6b11689633a57fb1d14981a127650a3e7410f2870940e', ...
        'release_tag',cfg.release_tag,'reference_expression',refExpression,'reference_rpm',refRpm, ...
        'stop_time_s',30,'solver',get_param(mdl,'Solver'),'rel_tol',get_param(mdl,'RelTol'), ...
        'abs_tol',get_param(mdl,'AbsTol'),'max_step',get_param(mdl,'MaxStep'), ...
        'fast_restart',get_param(mdl,'FastRestart'),'motor_initial_rpm',0,'crank_initial_rpm',0, ...
        'integrator_initial',0,'faults_off',true,'seal_leak_plunger',1, ...
        'simscape_log_limit_data','off','matlab_version',version,'run_time',char(datetime('now')));
    save(fullfile(outDir,'simulation_output.mat'),'simOut','cfg','meta','-v7.3');

    m=triplex_metrics(simOut,cfg);
    writetable(m.rev,fullfile(outDir,'revolution_metrics.csv'));
    n=height(m.rev);
    if n<54, error('Only %d complete revolutions; 54 required.',n); end

    directLeak=NaN;
    leakUnit='not_available';
    try
        L=simOut.simlog_sm_pump_triplex;
        hits=L.find('Orifice');
        if isa(hits,'simscape.logging.Node')
            hits={hits};
        end
        for hi=1:numel(hits)
            node=hits{hi};
            if node.hasChild('q_A')
                ser=node.child('q_A').get('series');
                directLeak=mean(ser.values());
                leakUnit=ser.DataInfo.Units;
                break;
            end
        end
    catch
    end

    windows=table();
    for bi=1:3
        r0=n-53+(bi-1)*18;
        ri=r0:r0+17;
        r=m.rev(ri,:);
        t0=r.t0(1); t1=r.t1(end);
        dt=m.raw.time_s>=t0 & m.raw.time_s<=t1;
        tw=m.raw.time_s(dt);
        flow=m.raw.Q_m3s(dt); dp=m.raw.dp_Pa(dt); pe=m.raw.P_e_W(dt); crank=m.raw.crank_rpm(dt);
        motorVal=mean(crank)*2;
        try
            mot=simOut.logsout_sm_pump_triplex.getElement('wMotor_sim').Values;
            idx=mot.Time>=t0 & mot.Time<=t1;
            motorVal=mean(mot.Data(idx));
        catch
        end
        win=table(bi,r.rev(1),r.rev(end),t0,t1, ...
            trapz(tw,crank)/(t1-t0),motorVal, ...
            trapz(tw,flow)/(t1-t0),trapz(tw,dp)/(t1-t0), ...
            trapz(tw,dp.*flow)/(t1-t0),trapz(tw,pe)/(t1-t0),directLeak, ...
            'VariableNames',{'window','first_rev','last_rev','t0','t1','crank_rpm','motor_rpm','flow_m3s','dp_Pa','hydraulic_power_W','electrical_power_W','direct_leak_flow'});
        windows=[windows;win];
    end
    writetable(windows,fullfile(outDir,'three_windows.csv'));
    fid=fopen(fullfile(outDir,'direct_leakage.txt'),'w');
    fprintf(fid,'direct_leak_available=%d\nunits=%s\nmean_window_value=%g\n',isfinite(directLeak),leakUnit,directLeak);
    fclose(fid);

    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',1);
    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',2);
    sm_pump_triplex_config_model(mdl,'Seal Leak','Off',3);
    close_system(mdl,0); loaded=false;
    diary('off');
    fprintf('V4 %s %s run %02d complete: %d revolutions area=%g\n',configName,levelName,runNumber,n,area);
catch ME
    try
        sm_pump_triplex_config_model(mdl,'Seal Leak','Off',1);
        sm_pump_triplex_config_model(mdl,'Seal Leak','Off',2);
        sm_pump_triplex_config_model(mdl,'Seal Leak','Off',3);
    catch
    end
    if loaded, close_system(mdl,0); end
    diary('off');
    fid=fopen(fullfile(outDir,'failure.txt'),'w');
    fprintf(fid,'%s\n',getReport(ME,'extended','hyperlinks','off'));
    fclose(fid);
    rethrow(ME);
end
end

function markOutput(block,name,idx)
ph=get_param(block,'PortHandles');
if numel(ph.Outport)<idx, error('Expected output port %d at %s.',idx,block); end
set_param(ph.Outport(idx),'DataLogging','on','DataLoggingNameMode','Custom','DataLoggingName',name);
end
