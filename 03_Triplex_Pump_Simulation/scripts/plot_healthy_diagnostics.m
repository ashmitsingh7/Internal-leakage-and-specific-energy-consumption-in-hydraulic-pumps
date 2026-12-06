function plot_healthy_diagnostics(outDir)
%PLOT_HEALTHY_DIAGNOSTICS Four diagnostic plots from the v2 exports. UNTESTED in v2.
raw = readtable(fullfile(outDir, 'healthy_raw_signals.csv'));
if isfile(fullfile(outDir, 'healthy_summary.csv'))
    S = readtable(fullfile(outDir, 'healthy_summary.csv'));
else
    S = readtable(fullfile(outDir, 'REJECTED_healthy_summary.csv'));
end
hasWin = ~isnan(S.t_start_s(1));
t = raw.time_s;

fig = figure('Color', 'w', 'Position', [100 100 900 900]);
tiledlayout(4, 1, 'TileSpacing', 'compact');

nexttile;
plot(t, raw.crank_rpm);
ylabel('rpm'); title('Crank speed (Simscape log)'); addWin(S, hasWin);

nexttile;
plot(t, raw.Q_m3s * 6e4);
ylabel('Q (lpm)'); title('Useful flow at discharge section'); addWin(S, hasWin);

nexttile;
plot(t, raw.p_in_Pa / 1e5, t, raw.p_out_Pa / 1e5);
legend('p_{in}', 'p_{out}', 'Location', 'best');
ylabel('Pressure (bar)'); title('Inlet and outlet pressure (gauge reference unverified)'); addWin(S, hasWin);

nexttile;
plot(t, raw.P_e_W);
ylabel('P_e (W)'); xlabel('Time (s)');
title('DC input (configured V x measured branch current)'); addWin(S, hasWin);

exportgraphics(fig, fullfile(outDir, 'healthy_diagnostics.png'), 'Resolution', 200);
fprintf('Saved %s\n', fullfile(outDir, 'healthy_diagnostics.png'));
end

function addWin(S, hasWin)
if hasWin
    xline(S.t_start_s(1), ':');
    xline(S.t_end_s(1), ':');
end
end
