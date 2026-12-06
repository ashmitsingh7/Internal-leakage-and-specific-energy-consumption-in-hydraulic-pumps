function triplex_check_output(simOut, requiredNames)
%TRIPLEX_CHECK_OUTPUT Safe presence check for a Simulink.SimulationOutput.
if isprop(simOut,'ErrorMessage') && ~isempty(simOut.ErrorMessage)
    error('triplex:simFailed','Simulation error: %s', simOut.ErrorMessage);
end
have = simOut.who;
missing = requiredNames(~ismember(requiredNames, have));
if ~isempty(missing)
    error('triplex:missingOutput', ...
        'Missing from output: %s. Present: %s', ...
        strjoin(missing,', '), strjoin(have(:)',', '));
end
end
