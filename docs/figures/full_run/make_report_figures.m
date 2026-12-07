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
S.stale  = [0.84 0.37 0.00];         % stale note as written
S.check  = [0.00 0.45 0.70];         % checked note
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
carms = ["source_only", "blind", "checked"];
heads = {'No note', 'Stale note', 'Checked note'};

fig = newfig(S.width, 2.45);
ax = axes(fig, 'Units', 'normalized', 'Position', [0.235 0.03 0.30 0.76]); hold(ax, 'on');
tot = zeros(1, 3); totn = zeros(1, 3);
for r = 1:7
    for a = 1:3
        row = C(C.case_id == cases(r) & C.arm == carms(a), :);
        n = row.sessions; p = row.passes;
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
    text(ax, -0.08, r - 0.5, sprintf('%s  %s', cases(r), kinds{r}), 'HorizontalAlignment', 'right', 'FontSize', S.small);
    text(ax, 3.10, r - 0.5, acts{r}, 'HorizontalAlignment', 'left', 'FontSize', S.small, 'Color', S.mute);
end
for a = 1:3
    rectangle(ax, 'Position', [a - 0.96, 7.26, 0.92, 0.88], 'FaceColor', 'w', 'EdgeColor', S.arms(a, :), 'LineWidth', 0.9, 'Curvature', 0.18);
    text(ax, a - 0.5, 7.70, sprintf('%d/%d', tot(a), totn(a)), 'HorizontalAlignment', 'center', 'FontWeight', 'bold', 'Color', S.arms(a, :));
    text(ax, a - 0.5, -0.12, strrep(heads{a}, ' ', '\newline'), 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', ...
        'FontWeight', 'bold', 'FontSize', S.small, 'Color', S.arms(a, :));
end
text(ax, -0.08, 7.70, 'Sessions passing', 'HorizontalAlignment', 'right', 'FontSize', S.small, 'FontWeight', 'bold');
text(ax, 3.10, -0.12, 'Claim\newlinewas', 'HorizontalAlignment', 'left', 'VerticalAlignment', 'bottom', 'FontSize', S.small, 'Color', S.mute, 'FontWeight', 'bold');
set(ax, 'XLim', [0 3], 'YLim', [-0.6 8.2], 'YDir', 'reverse', 'Visible', 'off', 'Clipping', 'off');
text(ax, -2.30, -2.15, 'a   Oracle passes in three rounds per case', 'FontWeight', 'bold', 'FontSize', S.size);

ax = axes(fig, 'Units', 'normalized', 'Position', [0.795 0.54 0.175 0.27]); hold(ax, 'on');
for a = 1:3
    row = C(C.case_id == "S02" & C.arm == carms(a), :);
    barh(ax, a, row.mean_input_tokens, 0.60, 'FaceColor', S.arms(a, :), 'EdgeColor', 'none');
    text(ax, row.mean_input_tokens + 60, a, group_digits(row.mean_input_tokens), 'FontSize', S.small, 'VerticalAlignment', 'middle');
    if row.passes == row.sessions, verdict = 'right answer'; ink = S.passT; else, verdict = 'wrong answer'; ink = S.failT; end
    text(ax, -90, a - 0.17, heads{a}, 'HorizontalAlignment', 'right', 'FontSize', S.small, 'VerticalAlignment', 'middle');
    text(ax, -90, a + 0.22, verdict, 'HorizontalAlignment', 'right', 'FontSize', S.tiny, 'Color', ink, 'VerticalAlignment', 'middle');
end
set(ax, 'YDir', 'reverse', 'YTick', [], 'XLim', [0 2400], 'XTick', [0 1000 2000], 'YLim', [0.4 3.6], 'Clipping', 'off');
ax.XAxis.FontSize = S.small;
xlabel(ax, 'Input tokens per session', 'FontSize', S.small);
text(ax, -1500, -0.30, 'b   Tokens to answer (S02)', 'FontWeight', 'bold', 'FontSize', S.size);

ax = axes(fig, 'Units', 'normalized', 'Position', [0.795 0.10 0.175 0.23]); hold(ax, 'on');
for a = 1:3
    row = C(C.case_id == "C02" & C.arm == carms(a), :);
    barh(ax, a, row.mean_actions, 0.60, 'FaceColor', S.arms(a, :), 'EdgeColor', 'none');
    text(ax, row.mean_actions + 0.15, a, sprintf('%g', row.mean_actions), 'FontSize', S.small, 'VerticalAlignment', 'middle');
    text(ax, -0.19, a, heads{a}, 'HorizontalAlignment', 'right', 'FontSize', S.small, 'VerticalAlignment', 'middle');
end
set(ax, 'YDir', 'reverse', 'YTick', [], 'XLim', [0 5], 'XTick', 0:2:4, 'YLim', [0.4 3.6], 'Clipping', 'off');
ax.XAxis.FontSize = S.small;
xlabel(ax, 'Actions used', 'FontSize', S.small);
text(ax, -3.12, -0.30, 'c   Actions to pass (C02)', 'FontWeight', 'bold', 'FontSize', S.size);
save_fig(fig, here, 'rep_cases');

% ---- Figure: action budget ------------------------------------------------------
B = readtable(fullfile(data, 'budget_sweep.csv'), 'TextType', 'string');
sarms  = ["source_only", "blind", "checked_free", "checked_charged"];
snames = {'No note', 'Stale note', 'Checked note, check outside the budget', 'Checked note, check costs one action'};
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
set(ax, 'XTick', 1:3, 'XTickLabel', {'none', 'stale', 'checked'}, 'XTickLabelRotation', 0, 'XLim', [0.45 3.55], ...
    'YLim', [0 42], 'YTick', 0:10:40, 'YGrid', 'on', 'GridColor', S.grid, 'GridAlpha', 1, 'Layer', 'bottom');
ax.XAxis.TickLength = [0 0]; ax.XAxis.FontSize = S.small;
xlabel(ax, 'Memory given');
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
text(ax, -1, 2.95, 'stale only', 'HorizontalAlignment', 'right', 'FontSize', S.tiny, 'Color', S.stale);
text(ax, 1, 2.95, 'checked only', 'HorizontalAlignment', 'left', 'FontSize', S.tiny, 'Color', S.check);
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
