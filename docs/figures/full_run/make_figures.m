% Figures for the full SWE-bench Lite study and the cross-model runs.
%
% Reads the CSV files written by export_data.py and export_budget_sweep.py (folder data/) and writes one
% vector PDF and one PNG preview per figure next to this script.
%
%   matlab -batch "run('docs/figures/full_run/make_figures.m')"
%
% Nothing is computed here that changes a result: every number plotted is in data/.

here = fileparts(mfilename('fullpath'));
data = fullfile(here, 'data');

% ---- Style ------------------------------------------------------------------
S.font   = 'Arial';
S.size   = 8;
S.small  = 7;
S.width  = 5.5;                      % text width of the paper, inches
S.source = [0.42 0.45 0.50];         % source only
S.static = [0.84 0.37 0.00];         % static stale
S.select = [0.00 0.45 0.70];         % selective check
S.arms   = [S.source; S.static; S.select];
S.names  = {'Source only', 'Static stale', 'Selective check'};
S.ink    = [0.15 0.15 0.15];
S.grid   = [0.88 0.88 0.88];

set(groot, 'defaultAxesFontName', S.font, 'defaultTextFontName', S.font, ...
    'defaultAxesFontSize', S.size, 'defaultTextFontSize', S.size, ...
    'defaultAxesLineWidth', 0.6, 'defaultAxesTickDir', 'out', ...
    'defaultAxesBox', 'off', 'defaultAxesXColor', S.ink, 'defaultAxesYColor', S.ink, ...
    'defaultTextColor', S.ink, 'defaultAxesTickLength', [0.012 0.012]);

arms = ["source_only", "static_stale", "selective_stale"];

% ---- Figure 1: resolve rate, overall and by stratum ----------------------------
T = readtable(fullfile(data, 'resolve_rates.csv'), 'TextType', 'string');
groups = ["all", "named_drift_exposed", "named_drift_not_exposed", "no_named_drift"];
labels = {'All issues', 'Named drift,', 'Named drift,', 'No named'};
second = {'', 'in the packet', 'not in the packet', 'drift'};
rate = zeros(4, 3); low = rate; high = rate; n = zeros(4, 1); k = rate;
for g = 1:4
    for a = 1:3
        row = T(T.group == groups(g) & T.arm == arms(a), :);
        rate(g, a) = row.rate; low(g, a) = row.ci_low; high(g, a) = row.ci_high;
        k(g, a) = row.resolved; n(g) = row.n;
    end
end
fig = newfig(S.width, 2.45);
tl = tiledlayout(fig, 1, 1, 'Padding', 'compact');
ax = nexttile(tl); hold(ax, 'on');
b = bar(ax, rate, 0.78, 'EdgeColor', 'none');
for a = 1:3
    b(a).FaceColor = S.arms(a, :);
    x = b(a).XEndPoints;
    errorbar(ax, x, rate(:, a), rate(:, a) - low(:, a), high(:, a) - rate(:, a), ...
        'LineStyle', 'none', 'Color', S.ink, 'LineWidth', 0.6, 'CapSize', 2.5);
    for g = 1:4
        text(ax, x(g), high(g, a) + 1.2, sprintf('%d', k(g, a)), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', S.small);
    end
end
xline(ax, 1.5, '-', 'Color', S.grid, 'LineWidth', 0.6);
ticks = cell(1, 4);
for g = 1:4
    if isempty(second{g})
        ticks{g} = sprintf('%s\\newline{\\itn} = %d', labels{g}, n(g));
    else
        ticks{g} = sprintf('%s\\newline%s\\newline{\\itn} = %d', labels{g}, second{g}, n(g));
    end
end
set(ax, 'XTick', 1:4, 'XTickLabel', ticks, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, ...
    'Layer', 'bottom', 'XLim', [0.45 4.55], 'YLim', [0 52], 'YTick', 0:10:50);
ax.XAxis.TickLength = [0 0];
ylabel(ax, 'Issues resolved (%)');
lg = legend(ax, b, S.names, 'Location', 'northoutside', 'Orientation', 'horizontal', 'Box', 'off');
lg.ItemTokenSize = [10 8];
save_fig(fig, here, 'fig_swe_resolve');

% ---- Figure 2: agreement between the arms -------------------------------------
P = readtable(fullfile(data, 'patterns.csv'));
P = P(~(P.source_only == 0 & P.static_stale == 0 & P.selective_stale == 0), :);
P = sortrows(P, 'issues', 'descend');
Q = readtable(fullfile(data, 'pairs.csv'), 'TextType', 'string');
Q = Q(Q.group == "all", :);

fig = newfig(S.width, 2.55);
ax = axes(fig, 'Position', [0.185 0.47 0.335 0.40]); hold(ax, 'on');
m = height(P);
bar(ax, 1:m, P.issues, 0.62, 'FaceColor', [0.30 0.33 0.38], 'EdgeColor', 'none');
for j = 1:m
    text(ax, j, P.issues(j) + 1.5, sprintf('%d', P.issues(j)), 'HorizontalAlignment', 'center', ...
        'VerticalAlignment', 'bottom', 'FontSize', S.small);
end
set(ax, 'XLim', [0.4 m + 0.6], 'XTick', [], 'YLim', [0 68], 'YTick', 0:20:60, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
ax.XAxis.Visible = 'off';
ylabel(ax, 'Issues');
text(ax, -0.50, 1.14, 'a   Arms that resolved an issue', 'Units', 'normalized', 'FontWeight', 'bold', ...
    'FontSize', S.size, 'HorizontalAlignment', 'left');

ax = axes(fig, 'Position', [0.185 0.10 0.335 0.31]); hold(ax, 'on');
M = [P.source_only, P.static_stale, P.selective_stale];
for a = 1:3
    y = 4 - a;
    for j = 1:m
        if M(j, a) == 1
            plot(ax, j, y, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', S.arms(a, :), 'MarkerEdgeColor', 'none');
        else
            plot(ax, j, y, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', [0.90 0.90 0.90], 'MarkerEdgeColor', 'none');
        end
    end
end
for j = 1:m
    on = find(M(j, :) == 1);
    if numel(on) > 1
        plot(ax, [j j], [4 - on(1), 4 - on(end)], '-', 'Color', [0.30 0.33 0.38], 'LineWidth', 0.9);
        for a = on
            plot(ax, j, 4 - a, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', S.arms(a, :), 'MarkerEdgeColor', 'none');
        end
    end
end
set(ax, 'XLim', [0.4 m + 0.6], 'YLim', [0.4 3.6], 'XTick', [], 'YTick', []);
ax.XAxis.Visible = 'off'; ax.YAxis.Visible = 'off';
for a = 1:3
    text(ax, 0.25, 4 - a, S.names{a}, 'HorizontalAlignment', 'right', 'FontSize', S.small);
end

ax = axes(fig, 'Position', [0.615 0.17 0.365 0.70]); hold(ax, 'on');
order = ["static_stale", "selective_stale"; "source_only", "static_stale"; "source_only", "selective_stale"];
rowname = {'Static stale vs. selective check', 'Source only vs. static stale', 'Source only vs. selective check'};
for r = 1:3
    row = Q(Q.first == order(r, 1) & Q.second == order(r, 2), :);
    y = 4 - r;
    c1 = S.arms(arms == order(r, 1), :); c2 = S.arms(arms == order(r, 2), :);
    barh(ax, y, -row.only_first, 0.46, 'FaceColor', c1, 'EdgeColor', 'none');
    barh(ax, y, row.only_second, 0.46, 'FaceColor', c2, 'EdgeColor', 'none');
    text(ax, -row.only_first - 0.8, y, sprintf('%d', row.only_first), 'HorizontalAlignment', 'right', 'FontSize', S.small);
    text(ax, row.only_second + 0.8, y, sprintf('%d', row.only_second), 'HorizontalAlignment', 'left', 'FontSize', S.small);
    text(ax, -27, y + 0.43, rowname{r}, 'HorizontalAlignment', 'left', 'FontSize', S.small);
    text(ax, 27, y + 0.43, sprintf('{\\itp} = %.2f', row.p_exact), 'HorizontalAlignment', 'right', 'FontSize', S.small);
end
for r = 1:3
    plot(ax, [0 0], [4 - r - 0.30, 4 - r + 0.30], '-', 'Color', S.ink, 'LineWidth', 0.6);
end
text(ax, -27, 0.52, '\leftarrow first arm only', 'HorizontalAlignment', 'left', 'FontSize', S.small, 'Color', [0.45 0.45 0.45]);
text(ax, 27, 0.52, 'second arm only \rightarrow', 'HorizontalAlignment', 'right', 'FontSize', S.small, 'Color', [0.45 0.45 0.45]);
set(ax, 'XLim', [-27 27], 'YLim', [0.3 3.85], 'YTick', [], 'XTick', -20:10:20, ...
    'XTickLabel', {'20', '10', '0', '10', '20'});
ax.YAxis.Visible = 'off';
xlabel(ax, 'Issues');
text(ax, 0, 1.08, 'b   Discordant pairs', 'Units', 'normalized', 'FontWeight', 'bold', ...
    'FontSize', S.size, 'HorizontalAlignment', 'left');
save_fig(fig, here, 'fig_swe_agreement');

% ---- Figure 3: what a session costs and how it ends ---------------------------
I = readtable(fullfile(data, 'per_issue.csv'), 'TextType', 'string');
fig = newfig(S.width, 2.3);
tl = tiledlayout(fig, 1, 10, 'TileSpacing', 'compact', 'Padding', 'compact');

ax = nexttile(tl, [1 3]); hold(ax, 'on');
for a = 1:3
    v = I.(arms(a) + "_input_tokens") / 1000;
    boxchart(ax, a * ones(size(v)), v, 'BoxFaceColor', S.arms(a, :), 'BoxFaceAlpha', 0.55, ...
        'WhiskerLineColor', S.ink, 'BoxEdgeColor', S.arms(a, :), 'MarkerStyle', '.', 'MarkerColor', S.arms(a, :), ...
        'MarkerSize', 4, 'BoxWidth', 0.55, 'LineWidth', 0.7);
    text(ax, a, 1150, sprintf('%.0f', mean(v)), 'HorizontalAlignment', 'center', 'FontSize', S.small);
end
set(ax, 'YScale', 'log', 'XLim', [0.4 3.6], 'XTick', 1:3, 'XTickLabel', {'Source', 'Static', 'Select.'}, 'XTickLabelRotation', 0, ...
    'YLim', [5 1500], 'YTick', [10 100 1000], 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, 'YMinorGrid', 'off', 'Layer', 'bottom');
ylabel(ax, 'Input tokens per issue (thousands)');
panel_title(ax, 'a', 'Tokens', S);

ax = nexttile(tl, [1 3]); hold(ax, 'on');
for a = 1:3
    v = I.(arms(a) + "_actions");
    boxchart(ax, a * ones(size(v)), v, 'BoxFaceColor', S.arms(a, :), 'BoxFaceAlpha', 0.55, ...
        'WhiskerLineColor', S.ink, 'BoxEdgeColor', S.arms(a, :), 'MarkerStyle', '.', 'MarkerColor', S.arms(a, :), ...
        'MarkerSize', 4, 'BoxWidth', 0.55, 'LineWidth', 0.7);
    text(ax, a, 33.2, sprintf('%.1f', mean(v)), 'HorizontalAlignment', 'center', 'FontSize', S.small);
end
yline(ax, 30, '--', 'Color', [0.5 0.5 0.5], 'LineWidth', 0.6);
set(ax, 'XLim', [0.4 3.6], 'XTick', 1:3, 'XTickLabel', {'Source', 'Static', 'Select.'}, 'XTickLabelRotation', 0, 'YLim', [0 35], ...
    'YTick', 0:10:30, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
ylabel(ax, 'Actions per session');
panel_title(ax, 'b', 'Actions', S);

ax = nexttile(tl, [1 4]); hold(ax, 'on');
parts = zeros(3, 3);
for a = 1:3
    solved = I.(arms(a) + "_resolved") == 1;
    empty = I.(arms(a) + "_patch_bytes") == 0;
    parts(a, :) = [sum(solved), sum(~solved & ~empty), sum(~solved & empty)];
end
shade = [0.10 0.55 0.42; 0.70 0.72 0.75; 0.90 0.90 0.90];
bs = bar(ax, 1:3, parts, 0.62, 'stacked', 'EdgeColor', 'none');
for j = 1:3
    bs(j).FaceColor = shade(j, :);
end
base = [zeros(3, 1), cumsum(parts(:, 1:2), 2)];
for a = 1:3
    for j = 1:3
        colour = S.ink; if j == 1, colour = [1 1 1]; end
        text(ax, a, base(a, j) + parts(a, j) / 2, sprintf('%d', parts(a, j)), 'HorizontalAlignment', 'center', ...
            'FontSize', S.small, 'Color', colour);
    end
end
kinds = {'Resolved', {'Patch,', 'unresolved'}, 'No patch'};
for j = 1:3
    text(ax, 3.42, base(3, j) + parts(3, j) / 2, kinds{j}, 'HorizontalAlignment', 'left', 'FontSize', S.small);
end
set(ax, 'XLim', [0.4 5.3], 'XTick', 1:3, 'XTickLabel', {'Source', 'Static', 'Select.'}, 'XTickLabelRotation', 0, ...
    'YLim', [0 300], 'YTick', 0:100:300);
ylabel(ax, 'Issues');
panel_title(ax, 'c', 'Outcome', S);
save_fig(fig, here, 'fig_swe_cost');

% ---- Figure 4: repositories ----------------------------------------------------
R = readtable(fullfile(data, 'by_repo.csv'), 'TextType', 'string');
big = R(R.issues >= 16, :); rest = R(R.issues < 16, :);
names = extractAfter(big.repo, "/");
names(names == "scikit-learn") = "scikit-learn";
counts = [big.source_only, big.static_stale, big.selective_stale; sum(rest.source_only), sum(rest.static_stale), sum(rest.selective_stale)];
total = [big.issues; sum(rest.issues)];
names = [names; "other (" + height(rest) + ")"];
share = 100 * counts ./ total;
fig = newfig(S.width, 2.25);
tl = tiledlayout(fig, 1, 1, 'Padding', 'compact');
ax = nexttile(tl); hold(ax, 'on');
b = bar(ax, share, 0.78, 'EdgeColor', 'none');
for a = 1:3
    b(a).FaceColor = S.arms(a, :);
    x = b(a).XEndPoints;
    for g = 1:numel(total)
        text(ax, x(g), share(g, a) + 0.8, sprintf('%d', counts(g, a)), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', S.small);
    end
end
ticks = cell(1, numel(total));
for g = 1:numel(total)
    ticks{g} = sprintf('%s\\newline{\\itn} = %d', names(g), total(g));
end
set(ax, 'XTick', 1:numel(total), 'XTickLabel', ticks, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, ...
    'Layer', 'bottom', 'XLim', [0.45 numel(total) + 0.55], 'YLim', [0 50], 'YTick', 0:10:50);
ax.XAxis.TickLength = [0 0];
ylabel(ax, 'Issues resolved (%)');
lg = legend(ax, b, S.names, 'Location', 'northeast', 'Box', 'off');
lg.ItemTokenSize = [10 8];
save_fig(fig, here, 'fig_swe_repos');

% ---- Figure 5: other models ----------------------------------------------------
M1 = readtable(fullfile(data, 'task1_models.csv'), 'TextType', 'string');
T2 = readtable(fullfile(data, 'task2_subset.csv'), 'TextType', 'string');
fig = newfig(S.width, 2.75);
tl = tiledlayout(fig, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

ax = nexttile(tl); hold(ax, 'on');
plot(ax, [0 100], [0 100], '-', 'Color', [0.6 0.6 0.6], 'LineWidth', 0.6);
orig = M1(M1.suite == "original_cases", :); cross = M1(M1.suite == "cross_file_cases", :);
xo = 100 * orig.blind_pass ./ orig.blind_n;   yo = 100 * orig.checked_pass ./ orig.checked_n;
xc = 100 * cross.blind_pass ./ cross.blind_n; yc = 100 * cross.checked_pass ./ cross.checked_n;
h1 = plot(ax, xo, yo, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', S.select, 'MarkerEdgeColor', 'w', 'LineWidth', 0.5);
h2 = plot(ax, xc, yc, 's', 'MarkerSize', 5.5, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', S.select, 'LineWidth', 0.9);
h3 = plot(ax, 100 * 6 / 21, 100 * 17 / 21, 'p', 'MarkerSize', 9, 'MarkerFaceColor', S.static, 'MarkerEdgeColor', 'w', 'LineWidth', 0.5);
text(ax, 100 * 6 / 21, 100 * 17 / 21 + 7, 'qwen3:8b', 'FontSize', S.small, 'HorizontalAlignment', 'center');
j = find(cross.model == "deepseek-v4-pro", 1);
text(ax, xc(j) - 3, yc(j) - 6, 'deepseek-v4-pro', 'FontSize', S.small, 'HorizontalAlignment', 'right');
j = find(cross.model == "grok-4.7", 1);
text(ax, xc(j) - 3, yc(j) - 6, 'grok-4.7', 'FontSize', S.small, 'HorizontalAlignment', 'right');
text(ax, 62, 55, 'no difference', 'Rotation', 45, 'FontSize', S.small, 'Color', [0.5 0.5 0.5], 'HorizontalAlignment', 'center');
set(ax, 'XLim', [0 104], 'YLim', [0 104], 'XTick', 0:25:100, 'YTick', 0:25:100, 'XGrid', 'on', 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom', 'DataAspectRatio', [1 1 1]);
xlabel(ax, 'Passes with the stale note as written (%)');
ylabel(ax, 'Passes with the checked note (%)');
lg = legend(ax, [h3 h1 h2], {'Original run', sprintf('Original cases,\n7 other models'), sprintf('Cross-file cases,\n6 models')}, ...
    'Location', 'southeast', 'Box', 'off', 'FontSize', S.small);
lg.ItemTokenSize = [8 8];
panel_title(ax, 'a', 'Controlled cases', S);

ax = nexttile(tl); hold(ax, 'on');
vals = [T2.source_only, T2.static_stale, T2.selective_stale];
b = bar(ax, vals, 0.78, 'EdgeColor', 'none');
for a = 1:3
    b(a).FaceColor = S.arms(a, :);
    x = b(a).XEndPoints;
    for g = 1:height(T2)
        text(ax, x(g), vals(g, a) + 0.2, sprintf('%d', vals(g, a)), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', S.small);
    end
end
ticks = {'qwen4-max', 'deepseek\newlineseed 1', 'deepseek\newlineseed 2', 'deepseek\newlineseed 3'};
set(ax, 'XTick', 1:4, 'XTickLabel', ticks, 'XTickLabelRotation', 0, 'YLim', [0 13], 'YTick', 0:2:12, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom', 'XLim', [0.45 4.55]);
ax.XAxis.TickLength = [0 0]; ax.XAxis.FontSize = S.small;
ylabel(ax, 'Issues resolved (of 13)');
lg = legend(ax, b, S.names, 'Location', 'northeast', 'Box', 'off', 'FontSize', S.small);
lg.ItemTokenSize = [8 6];
panel_title(ax, 'b', 'Reviewed SWE-bench subset', S);
save_fig(fig, here, 'fig_other_models');

% ---- Figure 6: action-budget sweep on the cross-file cases ---------------------
% Data from export_budget_sweep.py.
B = readtable(fullfile(data, 'budget_sweep.csv'), 'TextType', 'string');
sweep_arms  = ["source_only", "blind", "checked_charged", "checked_free"];
sweep_names = {'Source only', 'Stale note as written', 'Checked, check costs an action', 'Checked, check is free'};
sweep_color = [S.source; S.static; S.select; S.select];
sweep_face  = [S.source; S.static; S.select; 1 1 1];
sweep_mark  = {'o', 's', '^', '^'};
sweep_line  = {'-', '-', '-', '--'};
fig = newfig(S.width, 2.7);
tl = tiledlayout(fig, 1, 5, 'TileSpacing', 'compact', 'Padding', 'compact');

ax = nexttile(tl, [1 2]); hold(ax, 'on');
h = gobjects(1, 4);
for a = 1:4
    row = sortrows(B(B.model == "all" & B.arm == sweep_arms(a), :), 'max_actions');
    h(a) = plot(ax, row.max_actions, 100 * row.passes ./ row.sessions, [sweep_line{a} sweep_mark{a}], ...
        'Color', sweep_color(a, :), 'LineWidth', 1.1, 'MarkerSize', 4.5, ...
        'MarkerFaceColor', sweep_face(a, :), 'MarkerEdgeColor', sweep_color(a, :));
end
set(ax, 'XLim', [0.6 8.4], 'XTick', [1 2 3 4 6 8], 'YLim', [0 104], 'YTick', 0:25:100, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
xlabel(ax, 'Action budget');
ylabel(ax, 'Sessions passing (%)');
panel_title(ax, 'a', 'Four models pooled', S);

ax = nexttile(tl, [1 3]); hold(ax, 'on');
sweep_models = ["qwen4-max", "deepseek-v4.1-flash", "qwen3.8-max", "grok-4.7"];
vals = zeros(4, 4);
for m = 1:4
    for a = 1:4
        row = B(B.model == sweep_models(m) & B.arm == sweep_arms(a) & B.max_actions <= 4, :);
        vals(m, a) = sum(row.passes);
    end
end
b = bar(ax, vals, 0.86);
for a = 1:4
    b(a).FaceColor = sweep_face(a, :); b(a).EdgeColor = sweep_color(a, :); b(a).LineWidth = 0.7;
    x = b(a).XEndPoints;
    for m = 1:4
        text(ax, x(m), vals(m, a) + 0.5, sprintf('%d', vals(m, a)), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', S.small);
    end
end
ticks = {'qwen4-max', 'deepseek-flash', 'qwen3.8-max', 'grok-4.7'};
set(ax, 'XTick', 1:4, 'XTickLabel', ticks, 'XTickLabelRotation', 0, 'YLim', [0 38], 'YTick', 0:10:30, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom', 'XLim', [0.45 4.55]);
ax.XAxis.TickLength = [0 0]; ax.XAxis.FontSize = S.small;
ylabel(ax, 'Sessions passing (of 84)');
lg = legend(ax, b, sweep_names, 'Location', 'northeast', 'Box', 'off', 'FontSize', S.small);
lg.ItemTokenSize = [10 7];
panel_title(ax, 'b', 'Budgets of 1 to 4 actions', S);
save_fig(fig, here, 'fig_budget_sweep');

close all
disp('figures written')

% ---- Helpers -------------------------------------------------------------------
function fig = newfig(width, height)
    fig = figure('Visible', 'off', 'Units', 'inches', 'Position', [1 1 width height], ...
        'Color', 'w', 'PaperPositionMode', 'auto');
end

function save_fig(fig, folder, name)
    exportgraphics(fig, fullfile(folder, [name '.pdf']), 'ContentType', 'vector', 'BackgroundColor', 'white', 'Padding', 'figure');
    exportgraphics(fig, fullfile(folder, [name '.png']), 'Resolution', 300, 'BackgroundColor', 'white', 'Padding', 'figure');
end

function panel_title(ax, letter, text_, S)
    title(ax, sprintf('%s   %s', letter, text_), 'FontWeight', 'bold', 'FontSize', S.size);
    ax.TitleHorizontalAlignment = 'left';
end

function label_point(ax, table_, x, y, model, dx, dy, S)
    j = find(table_.model == model, 1);
    if ~isempty(j)
        text(ax, x(j) + dx, y(j) + dy, char(model), 'FontSize', S.small, 'VerticalAlignment', 'middle');
    end
end
