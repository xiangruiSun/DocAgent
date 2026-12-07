#!/usr/bin/env python3
"""Draw the case-study figures as SVG and print them to PDF.

    python docs/figures/make_figures.py            # SVG and PDF
    python docs/figures/make_figures.py --svg-only

The numbers are copied from the saved case results (results/task1 and
results/task1_stale_info); edit the specs below when a result changes, for
example when the source-only arm of C03 has been run. PDF export uses a
headless Chromium browser (Edge or Chrome); pass --browser to name one.
"""

from __future__ import annotations

import argparse
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = 680
STYLE = (
    "text{font-family:'Segoe UI',Arial,Helvetica,sans-serif}"
    ".mono{font-family:Consolas,'Courier New',monospace}"
    ".t{font-size:14px;fill:#1F1E1D}.ts{font-size:12px;fill:#5F5E5A}.th{font-size:14px;font-weight:600;fill:#1F1E1D}"
    ".box{fill:#FFFFFF;stroke:#B4B2A9}.arr{stroke:#5F5E5A;stroke-width:1.5;fill:none}"
    ".c-red>rect,rect.c-red,circle.c-red{fill:#FCEBEB;stroke:#A32D2D}.c-red>.th{fill:#791F1F}.c-red>.ts{fill:#A32D2D}"
    ".c-teal>rect,rect.c-teal,circle.c-teal{fill:#E1F5EE;stroke:#0F6E56}.c-teal>.th{fill:#085041}.c-teal>.ts{fill:#0F6E56}"
    ".c-gray>rect,rect.c-gray,circle.c-gray{fill:#F1EFE8;stroke:#5F5E5A}.c-gray>.th{fill:#444441}.c-gray>.ts{fill:#5F5E5A}"
    ".c-purple>rect,rect.c-purple{fill:#EEEDFE;stroke:#534AB7}.c-purple>.th{fill:#3C3489}.c-purple>.ts{fill:#534AB7}"
    ".c-blue>rect,rect.c-blue{fill:#E6F1FB;stroke:#185FA5}.c-blue>.th{fill:#0C447C}.c-blue>.ts{fill:#185FA5}"
)
MARKER = '<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#5F5E5A" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker>'
RED, TEAL = "#E24B4A", "#1D9E75"


def text(x: float, y: float, value: str, cls: str = "ts", anchor: str = "middle", mono: bool = False) -> str:
    return f'<text class="{cls}{" mono" if mono else ""}" x="{x:g}" y="{y:g}" text-anchor="{anchor}" dominant-baseline="central">{html.escape(value)}</text>'


def box(x: float, y: float, w: float, h: float, tone: str, lines: list[tuple[float, str, str, bool]], rx: int = 4) -> str:
    """A coloured box with centred text lines given as (y, text, class, mono)."""
    inner = "".join(text(x + w / 2, ty, value, cls, mono=mono) for ty, value, cls, mono in lines)
    return f'<g class="c-{tone}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" stroke-width="0.5"/>{inner}</g>'


def arrow(x1: float, y1: float, x2: float, y2: float) -> str:
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" class="arr" marker-end="url(#arrow)"/>'


def strike(cx: float, y: float, value: str, colour: str) -> str:
    half = len(value) * 3.4
    return f'<line x1="{cx - half:g}" y1="{y:g}" x2="{cx + half:g}" y2="{y:g}" stroke="{colour}" stroke-width="1"/>'


def legend(y: float, red_label: str, teal_label: str) -> str:
    width_red, width_teal = 18 + len(red_label) * 6.3, 18 + len(teal_label) * 6.3
    start = W / 2 - (width_red + 24 + width_teal) / 2
    second = start + width_red + 24
    return (f'<rect class="c-red" x="{start:g}" y="{y:g}" width="12" height="12" rx="2" stroke-width="0.5"/>' + text(start + 18, y + 6, red_label, anchor="start")
            + f'<rect class="c-teal" x="{second:g}" y="{y:g}" width="12" height="12" rx="2" stroke-width="0.5"/>' + text(second + 18, y + 6, teal_label, anchor="start"))


def wrap(height: int, title: str, body: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img"><title>{html.escape(title)}</title><defs>{MARKER}<style>{STYLE}</style></defs><rect width="{W}" height="{height}" fill="#FFFFFF"/>{body}</svg>\n'


def lane_figure(spec: dict) -> str:
    """One case: a label strip, the task and the upstream change, then one row per arm."""
    parts = []
    for index, (label, tone) in enumerate(zip(spec["strip"], ("gray", "gray", "teal"))):
        parts.append(box(40 + 205 * index, 20, 190, 28, tone, [(34, label, "ts", False)], rx=14))
    task_w = spec["task_w"]
    parts.append(box(40, 60, task_w, 66, "gray", [(80, spec["task"], "th", False), (104, spec["task_code"], "ts", True)], rx=8))
    change_x = 40 + task_w + 20
    change_w = 640 - change_x
    parts.append(box(change_x, 60, change_w, 66, "gray", [(78, spec["change"], "th", False)], rx=8))
    old_w, new_w = spec["old_w"], spec["new_w"]
    start = change_x + (change_w - (old_w + 28 + new_w)) / 2
    parts.append(box(start, 94, old_w, 24, "red", [(106, spec["old"], "ts", True)]))
    parts.append(strike(start + old_w / 2, 106, spec["old"], RED))
    parts.append(arrow(start + old_w + 5, 106, start + old_w + 23, 106))
    parts.append(box(start + old_w + 28, 94, new_w, 24, "teal", [(106, spec["new"], "ts", True)]))
    for column in spec["columns"]:
        if column.get("anchor") == "start":
            parts.append(text(column["x"], 148, column["header"], anchor="start"))
        else:
            parts.append(text(column["x"] + column["w"] / 2, 148, column["header"]))
    parts.append(text(608, 148, spec["check_header"]))
    for index, row in enumerate(spec["rows"]):
        centre = 188 + 70 * index
        lines = [(centre, row["label"], "th", False)] if not row.get("sub") else [(centre - 9, row["label"], "th", False), (centre + 10, row["sub"], "ts", False)]
        parts.append(box(40, centre - 28, 110, 56, row["tone"], lines, rx=8))
        right = 150
        for column, cell in zip(spec["columns"], row["cells"]):
            x, w, kind = column["x"], column["w"], cell["kind"]
            if kind in {"empty", "pill", "repair"}:
                parts.append(arrow(right + 2, centre, x - 4, centre))
                right = x + w
            if kind == "empty":
                parts.append(f'<rect class="box" x="{x:g}" y="{centre - 22:g}" width="{w:g}" height="44" rx="4" stroke-width="0.5" stroke-dasharray="4 3"/>' + text(x + w / 2, centre, cell["text"]))
            elif kind == "pill":
                parts.append(box(x, centre - 22, w, 44, cell["tone"], [(centre, cell["text"], cell.get("cls", "ts"), cell.get("mono", True))]))
            elif kind == "repair":
                parts.append(box(x, centre - 26, w, 52, "teal", [(centre - 10, cell["old"], "ts", True), (centre + 11, cell["new"], "th", cell.get("mono", True))]))
                parts.append(strike(x + w / 2, centre - 10, cell["old"], TEAL))
            elif kind == "bar":
                length = round(100 * cell["value"] / cell["max"])
                parts.append(f'<rect class="c-gray" x="{x:g}" y="{centre - 16:g}" width="{length}" height="10" rx="2" stroke-width="0.5"/>' + text(x + length + 6, centre - 11, cell["label"], "th", anchor="start") + text(x, centre + 12, cell["sub"], anchor="start"))
            elif kind == "dots":
                parts.append(text(x + 10, centre, str(cell["n"]), "th", anchor="start"))
                for dot in range(cell["of"]):
                    cls, extra = ("c-teal", "") if dot < cell["n"] else ("box", ' stroke-dasharray="2 2"')
                    parts.append(f'<circle class="{cls}" cx="{x + 31 + 16 * dot:g}" cy="{centre:g}" r="5" stroke-width="0.5"{extra}/>')
        verdict, score = row["result"]
        if verdict == "na":
            parts.append(text(608, centre, score))
        else:
            tone = "teal" if verdict == "pass" else "red"
            mark = (f'<path d="M586 {centre}L591 {centre + 5}L599 {centre - 5}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>' if verdict == "pass"
                    else f'<path d="M587 {centre - 5}L597 {centre + 5}M597 {centre - 5}L587 {centre + 5}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-linecap="round"/>')
            parts.append(f'<circle class="c-{tone}" cx="592" cy="{centre}" r="12" stroke-width="0.5"/>' + mark + text(624, centre, score, "th"))
    parts.append(text(W / 2, 386, spec["takeaway"], "th"))
    parts.append(legend(404, *spec["legend"]))
    return wrap(436, spec["title"], "".join(parts))


def overview(cards: list[dict]) -> str:
    """Three cards: what went stale, what DocAgent did with the note, what that bought."""
    parts = []
    for index, card in enumerate(cards):
        x = 40 + 207 * index
        centre = x + 93
        parts.append(f'<rect class="box" x="{x}" y="20" width="186" height="242" rx="8" stroke-width="0.5"/>')
        parts.append(text(centre, 42, card["kind"], "th") + text(centre, 61, card["case"]))
        parts.append(box(x + 12, 78, 162, 24, "red", [(90, card["old"], "ts", True)]) + strike(centre, 90, card["old"], RED))
        parts.append(arrow(centre, 104, centre, 116))
        parts.append(box(x + 12, 120, 162, 24, "teal", [(132, card["new"], "ts", True)]))
        parts.append(box(x + 12, 162, 162, 36, "teal", [(180, card["action"], "th", False)], rx=8))
        parts.append(text(centre, 224, card["advantage"], "th") + text(centre, 244, card["metric"]))
    parts.append(legend(278, "in the stale note", "in the code now"))
    return wrap(306, "Three cases, three kinds of staleness, three advantages", "".join(parts))


def pipeline() -> str:
    """The DocAgent pipeline as one left-to-right flow that fills the text width.

    Memory written at s, released routing and flagging, verification of every claim before the
    session, ranking of what changed by a learned utility, the context that results, and the fixed
    agent with its hidden tests.
    """
    parts = []
    rows = (80, 120, 160)          # top of the three rows
    row_h = 34
    mid = rows[1] + row_h / 2      # centre line of the flow

    def panel(x: float, w: float, title: str, sub: str | None = None) -> None:
        parts.append(f'<rect class="box" x="{x:g}" y="40" width="{w:g}" height="164" rx="10" stroke-width="0.5"/>')
        parts.append(text(x + w / 2, 54 if sub else 60, title, "th"))
        if sub:
            parts.append(text(x + w / 2, 69, sub))

    def stacked(x: float, y: float, w: float, tone: str, top: str, bottom: str, dashed: bool = False) -> None:
        if dashed:
            parts.append(f'<rect class="box" x="{x:g}" y="{y:g}" width="{w:g}" height="{row_h}" rx="6" stroke-width="0.5" stroke-dasharray="4 3"/>'
                         + text(x + w / 2, y + 11, top, "th") + text(x + w / 2, y + 25, bottom))
        else:
            parts.append(box(x, y, w, row_h, tone, [(y + 11, top, "th", False), (y + 25, bottom, "ts", False)], rx=6))

    def step(x: float, w: float, tone: str, number: str, name: str, first: str, second: str, tall: bool = False) -> None:
        y, h = (80, 114) if tall else (100, 74)
        centre = y + h / 2
        parts.append(box(x, y, w, h, tone, [(centre - 7, name, "th", False), (centre + 10, first, "ts", False), (centre + 24, second, "ts", False)], rx=6))
        edge = {"blue": "#185FA5", "purple": "#534AB7"}[tone]
        parts.append(f'<g class="c-{tone}"><circle cx="{x + w / 2:g}" cy="{centre - 25:g}" r="8" fill="#FFFFFF" stroke="{edge}" stroke-width="0.8"/>' + text(x + w / 2, centre - 25, number, "ts") + "</g>")

    def path(d: str) -> None:
        parts.append(f'<path d="{d}" class="arr" marker-end="url(#arrow)"/>')

    # Column positions: memory, route, flag, verify, verdicts, rank, context, agent.
    mem_x, mem_w = 6, 72
    route_x, flag_x, step_w = 90, 164, 66
    verify_x, verify_w = 238, 70
    verdict_x, verdict_w = 324, 92
    rank_x, rank_w = 430, 66
    ctx_x, ctx_w = 510, 96
    agent_x, agent_w = 618, 56

    panel(mem_x - 4, mem_w + 8, "Memory", "written at s")
    panel(route_x - 6, rank_x + rank_w - route_x + 12, "")
    parts.append(text(flag_x + step_w / 2, 60, "DocAgent", "th"))
    panel(ctx_x - 4, ctx_w + 8, "Context", "given to agent")

    # Inputs above the pipeline.
    task_cx = route_x + step_w / 2
    parts.append(box(task_cx - 28, 4, 56, 26, "gray", [(17, "Task", "th", False)], rx=6))
    parts.append(arrow(task_cx, 31, task_cx, 97))
    rank_cx = rank_x + rank_w / 2
    parts.append(box(rank_cx - 28, 4, 56, 26, "gray", [(17, "Task", "th", False)], rx=6))
    parts.append(arrow(rank_cx, 31, rank_cx, 77))
    source_cx = verify_x + verify_w / 2
    parts.append(box(source_cx - 72, 4, 144, 26, "gray", [(17, "Source at revision t", "th", False)], rx=6))

    # Stored claims.
    for y, name in zip(rows, ("claim A", "claim B", "claim C")):
        parts.append(box(mem_x, y, mem_w, row_h, "gray", [(y + row_h / 2, name, "th", False)], rx=6))
    parts.append(arrow(mem_x + mem_w + 1, mid, route_x - 3, mid))

    # Released steps, then the two steps added in this work.
    step(route_x, step_w, "blue", "1", "Route", "pick notes", "for task")
    step(flag_x, step_w, "blue", "2", "Flag", "changed", "files")
    step(verify_x, verify_w, "purple", "3", "Verify", "every claim,", "pre-session")
    parts.append(arrow(route_x + step_w + 1, mid, flag_x - 3, mid) + arrow(flag_x + step_w + 1, mid, verify_x - 3, mid))
    parts.append(arrow(source_cx, 31, source_cx, 97))

    # Verdict, then action.
    stacked(verdict_x, rows[0], verdict_w, "teal", "supported", "reuse")
    stacked(verdict_x, rows[1], verdict_w, "red", "contradicted", "repair")
    stacked(verdict_x, rows[2], verdict_w, "gray", "unresolved", "omit", dashed=True)
    fan = verify_x + verify_w + 7
    path(f"M{verify_x + verify_w + 1} {mid:g} L{verdict_x - 3} {mid:g}")
    path(f"M{fan} {mid:g} L{fan} {rows[0] + row_h / 2:g} L{verdict_x - 3} {rows[0] + row_h / 2:g}")
    path(f"M{fan} {mid:g} L{fan} {rows[2] + row_h / 2:g} L{verdict_x - 3} {rows[2] + row_h / 2:g}")

    # Learned ranking of what changed.
    step(rank_x, rank_w, "purple", "4", "Rank", "by learned", "utility", tall=True)
    for y in rows:
        parts.append(arrow(verdict_x + verdict_w + 1, y + row_h / 2, rank_x - 3, y + row_h / 2))

    # Resulting context.
    stacked(ctx_x, rows[0], ctx_w, "purple", "change digest", "top-ranked")
    stacked(ctx_x, rows[1], ctx_w, "teal", "claims A, B", "kept, rewritten")
    stacked(ctx_x, rows[2], ctx_w, "gray", "claim C", "see source", dashed=True)
    for y in rows:
        parts.append(arrow(rank_x + rank_w + 1, y + row_h / 2, ctx_x - 3, y + row_h / 2))

    # Fixed agent and hidden oracle.
    parts.append(box(agent_x, 76, agent_w, 56, "gray", [(94, "Coding", "th", False), (109, "agent", "th", False), (123, "(fixed)", "ts", False)], rx=6))
    parts.append(arrow(ctx_x + ctx_w + 5, 104, agent_x - 3, 104))
    parts.append(arrow(agent_x + agent_w / 2, 133, agent_x + agent_w / 2, 149))
    parts.append(box(agent_x, 152, agent_w, 46, "gray", [(168, "Tests", "th", False), (184, "pass / fail", "ts", False)], rx=6))

    # Legend.
    parts.append('<rect class="c-blue" x="196" y="214" width="12" height="12" rx="2" stroke-width="0.5"/>' + text(214, 220, "released DocAgent", anchor="start")
                 + '<rect class="c-purple" x="352" y="214" width="12" height="12" rx="2" stroke-width="0.5"/>' + text(370, 220, "added in this work", anchor="start"))
    return wrap(232, "DocAgent pipeline", "".join(parts))



def red(value: str) -> dict:
    return {"kind": "pill", "tone": "red", "text": value}


def teal(value: str, **extra) -> dict:
    return {"kind": "pill", "tone": "teal", "text": value, **extra}


NO_NOTE = {"kind": "empty", "text": "no note"}

S01 = {
    "title": "Case S01: changed interface, repaired note, correct code",
    "strip": ["Case: changed interface", "DocAgent: repairs the note", "Advantage: correct code"],
    "task_w": 250, "task": "Task: retry GET, HEAD only", "task_code": "Retry.DEFAULT = Retry(3)",
    "change": "Library renamed the keyword", "old": "method_whitelist", "new": "allowed_methods", "old_w": 136, "new_w": 140,
    "columns": [{"header": "Agent sees", "x": 168, "w": 140}, {"header": "Agent writes", "x": 329, "w": 140}, {"header": "Code runs?", "x": 490, "w": 80}],
    "check_header": "Tests",
    "rows": [
        {"label": "No memory", "tone": "gray", "cells": [NO_NOTE, red("method_whitelist="), red("TypeError")], "result": ("fail", "0/3")},
        {"label": "Unverified", "sub": "memory", "tone": "gray", "cells": [red("method_whitelist"), red("method_whitelist="), red("TypeError")], "result": ("fail", "0/3")},
        {"label": "DocAgent", "sub": "check + repair", "tone": "teal", "cells": [{"kind": "repair", "old": "method_whitelist", "new": "allowed_methods"}, teal("allowed_methods="), teal("runs", cls="th", mono=False)], "result": ("pass", "3/3")},
    ],
    "takeaway": "Both baselines wrote code that crashes; only the repaired note ran",
    "legend": ("stale, fails", "current, passes"),
}

C03 = {
    "title": "Case C03: moved test file, withheld note, agent not misled",
    "strip": ["Case: moved test file", "DocAgent: withholds the note", "Advantage: not misled"],
    "task_w": 230, "task": "Task: locate the tests", "task_code": "TestSerializer",
    "change": "Test file moved", "old": "test_serializer.py", "new": "test_itsdangerous/…", "old_w": 146, "new_w": 156,
    "columns": [{"header": "Agent sees", "x": 168, "w": 140}, {"header": "Agent answers", "x": 329, "w": 150}, {"header": "Searches", "x": 495, "w": 64}],
    "check_header": "Check",
    "rows": [
        {"label": "No memory", "tone": "gray", "cells": [NO_NOTE, {"kind": "empty", "text": "not run yet"}, {"kind": "blank"}], "result": ("na", "n/a")},
        {"label": "Unverified", "sub": "memory", "tone": "gray", "cells": [red("test_serializer.py"), red("test_serializer.py"), {"kind": "dots", "n": 0, "of": 2}], "result": ("fail", "0/3")},
        {"label": "DocAgent", "sub": "check + omit", "tone": "teal", "cells": [{"kind": "repair", "old": "test_serializer.py", "new": "withheld", "mono": False}, teal("test_itsdangerous/…"), {"kind": "dots", "n": 2, "of": 2}], "result": ("pass", "3/3")},
    ],
    "takeaway": "With the stale path withheld, the agent searched and found the new one",
    "legend": ("stale, wrong", "current, right"),
}

S02 = {
    "title": "Case S02: changed default value, repaired note, lower cost",
    "strip": ["Case: changed default value", "DocAgent: repairs the note", "Advantage: lower cost"],
    "task_w": 250, "task": "Task: report the default", "task_code": "DEFAULT_PBKDF2_ITERATIONS",
    "change": "Library raised the default", "old": "260000", "new": "600000", "old_w": 90, "new_w": 90,
    "columns": [{"header": "Agent sees", "x": 168, "w": 120}, {"header": "Answers", "x": 309, "w": 100}, {"header": "Cost (input tokens)", "x": 425, "w": 140, "anchor": "start"}],
    "check_header": "Check",
    "rows": [
        {"label": "No memory", "tone": "gray", "cells": [NO_NOTE, teal("600000", cls="th"), {"kind": "bar", "value": 1760, "max": 1760, "label": "1,760", "sub": "2 source reads"}], "result": ("pass", "3/3")},
        {"label": "Unverified", "sub": "memory", "tone": "gray", "cells": [red("260000"), {"kind": "pill", "tone": "red", "text": "260000", "cls": "th"}, {"kind": "bar", "value": 623, "max": 1760, "label": "623", "sub": "0 source reads"}], "result": ("fail", "0/3")},
        {"label": "DocAgent", "sub": "check + repair", "tone": "teal", "cells": [{"kind": "repair", "old": "260000", "new": "600000"}, teal("600000", cls="th"), {"kind": "bar", "value": 609, "max": 1760, "label": "609", "sub": "0 source reads"}], "result": ("pass", "3/3")},
    ],
    "takeaway": "Same right answer as reading the source, at about a third of the tokens",
    "legend": ("stale, wrong", "current, right"),
}

CARDS = [
    {"kind": "Changed interface", "case": "S01 · urllib3", "old": "method_whitelist", "new": "allowed_methods", "action": "Repairs the note", "advantage": "Correct code", "metric": "tests 0/3 → 3/3"},
    {"kind": "Moved test file", "case": "C03 · itsdangerous", "old": "test_serializer.py", "new": "test_itsdangerous/…", "action": "Withholds the note", "advantage": "Not misled", "metric": "answers 0/3 → 3/3"},
    {"kind": "Changed default value", "case": "S02 · Werkzeug", "old": "260000", "new": "600000", "action": "Repairs the note", "advantage": "Lower cost", "metric": "tokens 1,760 → 609"},
]

FIGURES = {
    "docagent_pipeline": pipeline,
    "case_overview": lambda: overview(CARDS),
    "case_s01_changed_interface": lambda: lane_figure(S01),
    "case_c03_moved_test_file": lambda: lane_figure(C03),
    "case_s02_changed_default": lambda: lane_figure(S02),
}


def find_browser(named: str | None) -> str | None:
    candidates = [named] if named else []
    candidates += [shutil.which(name) for name in ("msedge", "chrome", "chromium", "google-chrome", "chromium-browser")]
    candidates += [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    return next((c for c in candidates if c and Path(c).is_file()), None)


def to_pdf(browser: str, svg: str, target: Path) -> None:
    height = svg.split('height="', 1)[1].split('"', 1)[0]
    with tempfile.TemporaryDirectory(prefix="figure-pdf-") as temp:
        page = Path(temp) / "page.html"
        page.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{W}px {height}px;margin:0}}html,body{{margin:0;padding:0}}svg{{display:block}}</style></head><body>{svg}</body></html>', encoding="utf-8")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={Path(temp) / 'profile'}", f"--print-to-pdf={target}", page.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def main() -> int:
    parser = argparse.ArgumentParser(description="Draw the case-study figures")
    parser.add_argument("--svg-only", action="store_true")
    parser.add_argument("--browser")
    args = parser.parse_args()
    browser = None if args.svg_only else find_browser(args.browser)
    if not args.svg_only and not browser:
        print("no Chromium browser found for PDF export; pass --browser or use --svg-only", file=sys.stderr)
        return 2
    for name, draw in FIGURES.items():
        svg = draw()
        (HERE / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
        if browser:
            to_pdf(browser, svg, HERE / f"{name}.pdf")
        print(f"{name}: svg{' + pdf' if browser else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
