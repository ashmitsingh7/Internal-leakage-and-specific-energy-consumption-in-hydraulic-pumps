function triplex_collect_context(outDir, includeSimout)
%TRIPLEX_COLLECT_CONTEXT Gather files and model facts an agent needs. UNTESTED.
%   Run from the project folder with the Triplex project OPEN and smiData in the workspace.
%   Does not modify the model or the workspace. Writes everything to outDir.
%   triplex_collect_context                 -> ./context_collected, no big .mat files
%   triplex_collect_context('x', true)      -> also copies healthy_simout.mat
if nargin < 1 || isempty(outDir), outDir = fullfile(pwd,'context_collected'); end
if nargin < 2, includeSimout = false; end
if ~exist(outDir,'dir'), mkdir(outDir); end
srcDir = fullfile(outDir,'matlab_files'); if ~exist(srcDir,'dir'), mkdir(srcDir); end
logf = fullfile(outDir,'collect_log.txt');
fid = fopen(logf,'w'); cleaner = onCleanup(@() fclose(fid)); %#ok<NASGU>
say = @(varargin) fprintf(fid, varargin{:});

% 1. Environment
say('Collected: %s\nMATLAB version: %s\n\n', char(datetime('now')), version);
say('--- ver ---\n%s\n', evalc('ver'));
say('smiData in base workspace: %d\n', evalin('base','exist(''smiData'',''var'')'));
try
    p = matlab.project.rootProject;
    if isempty(p), say('Open project: none\n'); else, say('Open project: %s\n', char(p.RootFolder)); end
catch ME, say('Project query failed: %s\n', ME.message); end

% 2. Copy every project-level .m file by name (found with `which`)
names = {'triplex_series','analyse_triplex_run','diagnose_direct_sim','run_healthy_baseline', ...
    'run_leak_sweep','triplex_metrics','triplex_check_output','triplex_healthy_config', ...
    'plot_healthy_diagnostics','sm_pump_triplex_config_model','CAT_Pump_1051_DataFile_imported'};
for k = 1:numel(names)
    w = which(names{k});
    if isempty(w), say('MISSING (not on path): %s\n', names{k});
    else, copyfile(w, srcDir); say('copied: %s\n', w); end
end
% any other triplex_* / analyse_* / run_* / diagnose_* / plot_* scripts in the current tree
d = dir(fullfile(pwd,'*.m'));
for k = 1:numel(d)
    if ~isfile(fullfile(srcDir,d(k).name)), copyfile(fullfile(d(k).folder,d(k).name), srcDir); say('copied (cwd): %s\n', d(k).name); end
end

% 3. Run outputs
if exist('healthy_run','dir')
    od = fullfile(outDir,'healthy_run'); if ~exist(od,'dir'), mkdir(od); end
    f = dir(fullfile('healthy_run','*.csv'));
    for k = 1:numel(f), copyfile(fullfile(f(k).folder,f(k).name), od); end
    f = dir(fullfile('healthy_run','*.png'));
    for k = 1:numel(f), copyfile(fullfile(f(k).folder,f(k).name), od); end
    if includeSimout && isfile(fullfile('healthy_run','healthy_simout.mat'))
        copyfile(fullfile('healthy_run','healthy_simout.mat'), od);
    end
end
if isfile('cfg_saved.mat'), copyfile('cfg_saved.mat', outDir); end

% 4. Model inspection (read-only). Targets the open open items: 1.0731, speed ref, 24 V, sensors.
mdl = 'sm_pump_triplex';
try
    load_system(mdl);
    mf = fopen(fullfile(outDir,'model_inspection.txt'),'w'); c2 = onCleanup(@() fclose(mf)); %#ok<NASGU>
    blks = find_system(mdl,'LookUnderMasks','all','FollowLinks','on','Type','Block');
    fprintf(mf,'%d blocks\n\n[A] blocks with a parameter containing 1.0731\n',numel(blks));
    for i = 1:numel(blks)
        try
            dpar = get_param(blks{i},'DialogParameters');
            if isempty(dpar), continue, end
            fn = fieldnames(dpar);
            for j = 1:numel(fn)
                v = get_param(blks{i},fn{j});
                if ischar(v) && contains(v,'1.0731'), fprintf(mf,'%s | %s = %s\n',blks{i},fn{j},v); end
            end
        catch, end
    end
    fprintf(mf,'\n[B] blocks whose name contains Speed or RPM, with dialog values\n');
    for i = 1:numel(blks)
        if contains(blks{i},{'Speed','RPM','rpm'})
            dumpBlock(mf, blks{i});
        end
    end
    fprintf(mf,'\n[C] voltage source blocks\n');
    for i = 1:numel(blks)
        try
            ref = get_param(blks{i},'ReferenceBlock');
            if contains(ref,'oltage','IgnoreCase',true) && contains(ref,'ource','IgnoreCase',true)
                dumpBlock(mf, blks{i});
            end
        catch, end
    end
    fprintf(mf,'\n[D] pressure/flow sensor blocks and fluid properties\n');
    for i = 1:numel(blks)
        if contains(blks{i},{'Sensing_pq','Fluid_Properties','Fluid Properties','Isothermal'})
            dumpBlock(mf, blks{i});
        end
    end
    fprintf(mf,'\n[E] driver subsystem: all blocks under /Driver\n');
    for i = 1:numel(blks)
        if startsWith(blks{i},[mdl '/Driver']), fprintf(mf,'%s\n',blks{i}); end
    end
    say('model_inspection.txt written\n');
catch ME
    say('Model inspection failed: %s\n', ME.message);
end

% 5. Config
try
    cfg = triplex_healthy_config; %#ok<NASGU>
    say('--- cfg ---\n%s\n', evalc('disp(cfg)'));
catch ME, say('cfg failed: %s\n', ME.message); end
fprintf('Done. Zip the folder "%s" and send it.\n', outDir);
end

function dumpBlock(mf, b)
fprintf(mf,'%s\n',b);
try
    dpar = get_param(b,'DialogParameters');
    if ~isempty(dpar)
        fn = fieldnames(dpar);
        for j = 1:min(numel(fn),40)
            try
                v = get_param(b,fn{j});
                if ischar(v), fprintf(mf,'    %s = %s\n',fn{j},v); end
            catch, end
        end
    end
catch, end
end
