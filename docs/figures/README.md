# Case-study figures

One overview and three per-case figures, as PDF for slides and SVG as the editable source.

| File | Case | What it shows |
|---|---|---|
| `docagent_pipeline` | none | The pipeline: memory written as claims, released routing and freshness, the added claim check with its three verdicts, and the agent. |
| `case_overview` | all three | What went stale, what DocAgent did with the note, and what that bought. |
| `case_s01_changed_interface` | S01, urllib3 | A removed keyword. Only the repaired note produced code that runs. |
| `case_c03_moved_test_file` | C03, itsdangerous | A moved test file. With the stale path withheld, the agent searched and found the new one. |
| `case_s02_changed_default` | S02, Werkzeug | A changed default value. Right answer from the repaired note at about a third of the tokens. |

Regenerate with `python docs/figures/make_figures.py` (needs Edge or Chrome for the PDF step;
`--svg-only` skips it). The numbers are written in the script and come from `results/task1/` and
`results/task1_stale_info/`.

Read these with the figures:

- Each "0/3" or "3/3" is three rounds at temperature 0 with the same outcome, so effectively one observation.
- C03's source-only row is empty because that arm has not been run for C03.
- S01 is graded by an executable test; C03 and S02 by matching the answer string.
- The notes and tasks were written for the study; the code changes are real upstream commits.
