% Figures for the nine-page report.
%
% Reads the CSV files in data/ (written by export_data.py, export_budget_sweep.py and
% export_cases.py) and writes rep_cases, rep_budget and rep_benchmark as vector PDF and
% PNG next to this script.
%
%   matlab -batch "run('docs/figures/full_run/make_report_figures.m')"
%
% Nothing is computed here that changes a result: every number plotted is in data/.

here = fileparts(mfilename('fullpath'));
data = fullfile(here, 'data');

% ---- Style ------------------------------------------------------------------
S.font   = 'Arial';
S.size   = 8;
S.small  = 7;
S.tiny   = 6.5;
S.width  = 5.5;                      % text width of the paper, inches
S.source = [0.42 0.45 0.50];         % no stored note
S.stale  = [0.84 0.37 0.00];         % unverified memory
S.check  = [0.00 0.45 0.70];         % DocAgent, fixed policy
S.full   = [0.42 0.31 0.64];         % DocAgent, full method
S.arms   = [S.source; S.stale; S.check];
S.ink    = [0.15 0.15 0.15];
S.mute   = [0.45 0.45 0.45];
S.grid   = [0.88 0.88 0.88];
S.passF  = [0.80 0.92 0.87]; S.passT = [0.04 0.38 0.29];
S.partF  = [0.90 0.96 0.93];
S.failF  = [0.98 0.86 0.84]; S.failT = [0.62 0.12 0.10];
S.noneF  = [0.95 0.95 0.95];

set(groot, 'defaultAxesFontName', S.font, 'defaultTextFontName', S.font, ...
    'defaultAxesFontSize', S.size, 'defaultTextFontSize', S.size, ...
    'defaultAxesLineWidth', 0.6, 'defaultAxesTickDir', 'out', ...
    'defaultAxesBox', 'off', 'defaultAxesXColor', S.ink, 'defaultAxesYColor', S.ink, ...
    'defaultTextColor', S.ink, 'defaultAxesTickLength', [0.012 0.012]);

% ---- Figure: controlled cases ---------------------------------------------------
C = readtable(fullfile(data, 'case_outcomes.csv'), 'TextType', 'string');
cases = ["C01", "C02", "C03", "C04", "S01", "S02", "S03"];
kinds = {'moved implementation', 'changed signature', 'moved test file', 'harmless edit', ...
         'changed signature', 'changed default value', 'moved implementation'};
acts  = {'withheld', 'repaired', 'withheld', 'kept', 'repaired', 'repaired', 'repaired'};
carms = ["source_only", "blind", "checked", "adaptive"];
heads = {'No memory', 'Unverified memory', 'DocAgent (fixed)', 'DocAgent (full)'};
ccol  = [S.source; S.stale; S.check; S.full];
na    = numel(carms);

fig = newfig(S.width, 2.08);
ax = axes(fig, 'Units', 'normalized', 'Position', [0.247 0.035 0.345 0.745]); hold(ax, 'on');
tot = zeros(1, na); totn = zeros(1, na);
for r = 1:7
    for a = 1:na
        row = C(C.case_id == cases(r) & C.arm == carms(a), :);
        n = 0; p = 0;
        if ~isempty(row), n = row.sessions; p = row.passes; end
        if n == 0
            face = S.noneF; ink = S.mute; label = 'not run';
        else
            tot(a) = tot(a) + p; totn(a) = totn(a) + n;
            label = sprintf('%d/%d', p, n);
            if p == n,     face = S.passF; ink = S.passT;
            elseif p == 0, face = S.failF; ink = S.failT;
            else,          face = S.partF; ink = S.passT;
            end
        end
        rectangle(ax, 'Position', [a - 0.96, r - 0.94, 0.92, 0.88], 'FaceColor', face, 'EdgeColor', 'none', 'Curvature', 0.18);
        if n == 0
            text(ax, a - 0.5, r - 0.5, label, 'HorizontalAlignment', 'center', 'Color', ink, 'FontSize', S.tiny);
        else
            text(ax, a - 0.5, r - 0.5, label, 'HorizontalAlignment', 'center', 'Color', ink, 'FontWeight', 'bold');
        end
    end
    text(ax, -0.10, r - 0.5, sprintf('%s  %s', cases(r), kinds{r}), 'HorizontalAlignment', 'right', 'FontSize', S.small);
    text(ax, na + 0.12, r - 0.5, acts{r}, 'HorizontalAlignment', 'left', 'FontSize', S.small, 'Color', S.mute);
end
for a = 1:na
    rectangle(ax, 'Position', [a - 0.96, 7.26, 0.92, 0.88], 'FaceColor', 'w', 'EdgeColor', ccol(a, :), 'LineWidth', 0.9, 'Curvature', 0.18);
    if totn(a) > 0
        text(ax, a - 0.5, 7.70, sprintf('%d/%d', tot(a), totn(a)), 'HorizontalAlignment', 'center', 'FontWeight', 'bold', 'Color', ccol(a, :));
    end
    text(ax, a - 0.5, -0.12, strrep(heads{a}, ' ', '\newline'), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', ...
        'FontWeight', 'bold', 'FontSize', S.tiny, 'Color', ccol(a, :));
end
text(ax, -0.10, 7.70, 'Sessions passing', 'HorizontalAlignment', 'right', 'FontSize', S.small, 'FontWeight', 'bold');
text(ax, na + 0.12, -0.12, 'Claim\newlinewas', 'HorizontalAlignment', 'left', 'VerticalAlignment', 'bottom', 'FontSize', S.small, 'Color', S.mute, 'FontWeight', 'bold');
set(ax, 'XLim', [0 na], 'YLim', [-0.6 8.2], 'YDir', 'reverse', 'Visible', 'off', 'Clipping', 'off');
annotation(fig, 'textbox', [0.012 0.90 0.60 0.09], 'String', 'a   Oracle passes in three rounds per case', 'FontWeight', 'bold', ...
    'FontSize', S.size, 'FontName', S.font, 'EdgeColor', 'none', 'Margin', 0, 'VerticalAlignment', 'top', 'Color', S.ink);

% Panel b: the action-budget sweep, four hosted models pooled.
Bs = readtable(fullfile(data, 'budget_sweep.csv'), 'TextType', 'string');
barms = ["source_only", "blind", "checked_free", "checked_charged"];
bname = {'No memory', 'Unverified memory', 'DocAgent, \kappa = 0', 'DocAgent, \kappa = 1'};
bcol  = [S.source; S.stale; S.check; S.check];
bface = [S.source; S.stale; S.check; 1 1 1];
bmark = {'o', 's', '^', '^'};
bline = {'-', '-', '-', '--'};
ax = axes(fig, 'Units', 'normalized', 'Position', [0.752 0.165 0.235 0.665]); hold(ax, 'on');
patch(ax, [0.6 4.5 4.5 0.6], [0 0 128 128], [0.955 0.955 0.955], 'EdgeColor', 'none');
hb = gobjects(1, 4);
for a = [4 1 2 3]
    row = sortrows(Bs(Bs.model == "all" & Bs.arm == barms(a), :), 'max_actions');
    hb(a) = plot(ax, row.max_actions, 100 * row.passes ./ row.sessions, [bline{a} bmark{a}], 'Color', bcol(a, :), 'LineWidth', 1.0, ...
        'MarkerSize', 3.6, 'MarkerFaceColor', bface(a, :), 'MarkerEdgeColor', bcol(a, :));
end
set(ax, 'XLim', [0.6 8.4], 'XTick', [1 2 3 4 6 8], 'YLim', [0 128], 'YTick', 0:25:100, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'top');
ax.XAxis.FontSize = S.small; ax.YAxis.FontSize = S.small;
xlabel(ax, 'Action budget', 'FontSize', S.small);
ylabel(ax, 'Sessions passing (%)', 'FontSize', S.small);
lg = legend(ax, hb, bname, 'Location', 'northwest', 'Box', 'off', 'FontSize', S.tiny);
lg.ItemTokenSize = [11 6];
annotation(fig, 'textbox', [0.668 0.90 0.33 0.09], 'String', 'b   Action budget, four models', 'FontWeight', 'bold', ...
    'FontSize', S.size, 'FontName', S.font, 'EdgeColor', 'none', 'Margin', 0, 'VerticalAlignment', 'top', 'Color', S.ink);
save_fig(fig, here, 'rep_cases');

% ---- Figure: action budget ------------------------------------------------------
B = readtable(fullfile(data, 'budget_sweep.csv'), 'TextType', 'string');
sarms  = ["source_only", "blind", "checked_free", "checked_charged"];
snames = {'No memory', 'Unverified memory', 'DocAgent, check outside the budget', 'DocAgent, check costs one action'};
scol   = [S.source; S.stale; S.check; S.check];
sface  = [S.source; S.stale; S.check; 1 1 1];
smark  = {'o', 's', '^', '^'};
sline  = {'-', '-', '-', '--'};
swide  = [1.1 1.1 1.4 0.9];

fig = newfig(S.width, 2.45);
tl = tiledlayout(fig, 1, 5, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile(tl, [1 2]); hold(ax, 'on');
patch(ax, [0.6 4.5 4.5 0.6], [0 0 104 104], [0.955 0.955 0.955], 'EdgeColor', 'none');
text(ax, 0.85, 96, 'too few actions', 'FontSize', S.small, 'Color', S.mute);
text(ax, 0.85, 88, 'to verify the note', 'FontSize', S.small, 'Color', S.mute);
for a = [4 1 2 3]
    row = sortrows(B(B.model == "all" & B.arm == sarms(a), :), 'max_actions');
    plot(ax, row.max_actions, 100 * row.passes ./ row.sessions, [sline{a} smark{a}], ...
        'Color', scol(a, :), 'LineWidth', swide(a), 'MarkerSize', 4.5, ...
        'MarkerFaceColor', sface(a, :), 'MarkerEdgeColor', scol(a, :));
end
set(ax, 'XLim', [0.6 8.4], 'XTick', [1 2 3 4 6 8], 'YLim', [0 104], 'YTick', 0:25:100, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'top');
xlabel(ax, 'Action budget');
ylabel(ax, 'Sessions passing (%)');
panel_title(ax, 'a', 'Four models pooled', S);

ax = nexttile(tl, [1 3]); hold(ax, 'on');
smodels = ["qwen4-max", "deepseek-v4.1-flash", "qwen3.8-max", "grok-4.7"];
vals = zeros(4, 4);
for m = 1:4
    for a = 1:4
        row = B(B.model == smodels(m) & B.arm == sarms(a) & B.max_actions <= 4, :);
        vals(m, a) = sum(row.passes);
    end
end
b = bar(ax, vals, 0.86);
for a = 1:4
    b(a).FaceColor = sface(a, :); b(a).EdgeColor = scol(a, :); b(a).LineWidth = 0.7;
    x = b(a).XEndPoints;
    for m = 1:4
        text(ax, x(m), vals(m, a) + 0.5, sprintf('%d', vals(m, a)), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', S.small);
    end
end
ticks = {'qwen4-max', 'deepseek-flash', 'qwen3.8-max', 'grok-4.7'};
set(ax, 'XTick', 1:4, 'XTickLabel', ticks, 'XTickLabelRotation', 0, 'YLim', [0 52], 'YTick', 0:10:30, 'YGrid', 'on', ...
    'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom', 'XLim', [0.45 4.55]);
ax.XAxis.TickLength = [0 0]; ax.XAxis.FontSize = S.small;
ylabel(ax, 'Sessions passing (of 84)');
lg = legend(ax, b, snames, 'Location', 'northeast', 'Box', 'off', 'FontSize', S.small);
lg.ItemTokenSize = [10 7];
panel_title(ax, 'b', 'Budgets of 1 to 4 actions, by model', S);
save_fig(fig, here, 'rep_budget');

% ---- Figure: benchmark ----------------------------------------------------------
R = readtable(fullfile(data, 'resolve_rates.csv'), 'TextType', 'string');
P = readtable(fullfile(data, 'pairs.csv'), 'TextType', 'string');
D = readtable(fullfile(data, 'check_dispositions.csv'), 'TextType', 'string');
if ~isnumeric(D.claims), D.claims = str2double(D.claims); end
barms = ["source_only", "static_stale", "selective_stale"];

fig = newfig(S.width, 2.05);
tl = tiledlayout(fig, 1, 20, 'TileSpacing', 'compact', 'Padding', 'compact');

ax = nexttile(tl, [1 7]); hold(ax, 'on');
for a = 1:3
    row = R(R.group == "all" & R.arm == barms(a), :);
    bar(ax, a, row.rate, 0.66, 'FaceColor', S.arms(a, :), 'EdgeColor', 'none');
    errorbar(ax, a, row.rate, row.rate - row.ci_low, row.ci_high - row.rate, 'Color', S.ink, 'LineWidth', 0.7, 'CapSize', 4);
    text(ax, a, row.ci_high + 1.2, sprintf('%d', row.resolved), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'FontSize', S.small);
end
set(ax, 'XTick', 1:3, 'XTickLabel', {}, 'XTickLabelRotation', 0, 'XLim', [0.40 3.60], ...
    'YLim', [0 42], 'YTick', 0:10:40, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
ax.XAxis.TickLength = [0 0]; ax.XAxis.FontSize = S.small;
blabel = {{'no', 'memory'}, {'unverified', 'memory'}, {'DocAgent', '(fixed)'}};
for a = 1:3
    text(ax, a, -1.0, blabel{a}, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'FontSize', S.tiny - 0.5, 'Color', S.arms(a, :));
end
ylabel(ax, 'Issues resolved (%)');
panel_title(ax, 'a', 'Resolve rate', S);

ax = nexttile(tl, [1 6]); hold(ax, 'on');
counts = [D.claims(D.status == "supported"), D.claims(D.policy_action == "repair"), D.claims(D.policy_action == "omit")];
shade = [0.62 0.76 0.86; S.check; 0.10 0.25 0.45];
names = {'confirmed', 'repaired', 'withheld'};
for k = 1:3
    patch(ax, [1 counts(k) counts(k) 1], [k - 0.3 k - 0.3 k + 0.3 k + 0.3], shade(k, :), 'EdgeColor', 'none');
    text(ax, counts(k) * 1.3, k, sprintf('%d', counts(k)), 'FontSize', S.small, 'VerticalAlignment', 'middle');
end
set(ax, 'XScale', 'log', 'XLim', [1 5000], 'XTick', [1 10 100 1000], 'XTickLabel', {'1', '10', '100', '1000'}, 'XTickLabelRotation', 0, 'YDir', 'reverse', 'YTick', 1:3, ...
    'YTickLabel', names, 'YLim', [0.4 3.6], 'XGrid', 'on', 'XMinorGrid', 'off', ...
    'XMinorTick', 'off', 'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
ax.YAxis.TickLength = [0 0];
xlabel(ax, 'Claims (log scale)');
panel_title(ax, 'b', sprintf('The %d claims checked', sum(counts)), S);

ax = nexttile(tl, [1 7]); hold(ax, 'on');
groups = ["all", "named_drift_exposed"];
glabel = {'All 292', 'Stale claim, 45'};
for g = 1:2
    row = P(P.first == "static_stale" & P.second == "selective_stale" & P.group == groups(g), :);
    patch(ax, [-row.only_first 0 0 -row.only_first], [g - 0.28 g - 0.28 g + 0.28 g + 0.28], S.stale, 'EdgeColor', 'none');
    patch(ax, [0 row.only_second row.only_second 0], [g - 0.28 g - 0.28 g + 0.28 g + 0.28], S.check, 'EdgeColor', 'none');
    text(ax, -row.only_first - 0.8, g, sprintf('%d', row.only_first), 'HorizontalAlignment', 'right', 'FontSize', S.small);
    text(ax, row.only_second + 0.8, g, sprintf('%d', row.only_second), 'HorizontalAlignment', 'left', 'FontSize', S.small);
    text(ax, 19.5, g - 0.44, sprintf('p = %.2f', row.p_exact), 'HorizontalAlignment', 'right', 'FontSize', S.tiny, 'Color', S.mute);
end
plot(ax, [0 0], [0.3 2.62], '-', 'Color', S.ink, 'LineWidth', 0.6);
text(ax, -1, 2.95, 'unverified only', 'HorizontalAlignment', 'right', 'FontSize', S.tiny, 'Color', S.stale);
text(ax, 1, 2.95, 'DocAgent only', 'HorizontalAlignment', 'left', 'FontSize', S.tiny, 'Color', S.check);
set(ax, 'YDir', 'reverse', 'YTick', 1:2, 'YTickLabel', glabel, 'YLim', [0.3 3.2], 'XLim', [-20 20], 'XTick', -20:10:20, ...
    'XTickLabel', {'20', '10', '0', '10', '20'});
ax.YAxis.TickLength = [0 0]; ax.YAxis.FontSize = S.small;
xlabel(ax, 'Issues resolved by one only');
panel_title(ax, 'c', 'Paired difference', S);
save_fig(fig, here, 'rep_benchmark');

close all
disp('report figures written')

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

function s = group_digits(value)
    s = regexprep(sprintf('%d', round(value)), '(\d)(?=(\d{3})+$)', '$1,');
end
