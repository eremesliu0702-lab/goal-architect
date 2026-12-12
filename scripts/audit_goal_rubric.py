#!/usr/bin/env python3
"""Lint a structured goal draft. Grade measures format coverage, not task quality."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


FIELDS = {
    "goal": r"/(?:goal|persistent)\b|(?:目标|goal|objective)[:：]",
    "proof": r"(?:验证|验收|验收证据|verification|evidence)[:：]",
    "perimeter": r"(?:边界|范围|约束|boundaries|constraints|scope)[:：]",
    "done_signal": r"(?:完成条件|停止条件|stop when|done when)[:：]",
    "handoff_signal": r"(?:暂停条件|阻塞条件|pause if|blocked if)[:：]",
}
EMPTY = re.compile(
    r"(?:无|无要求|无边界|无所谓|随便改|不限|检查文件|尽量完善|直到满意|一直尝试|看起来不错|"
    r"none|n/a|anything|keep trying|make sure it works|until it looks good)[。.!！]*", re.I
)
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD)\b|待定|待补充|<path>|\[x\]|\.\.\.$", re.I | re.M)


def evaluate(text: str, label: str) -> dict:
    # Ignore example inputs and commentary outside the copy-ready section.
    section = re.split(r"(?m)^#{1,4}\s+可复制执行版.*$", text, maxsplit=1)
    line_text = re.sub(r"\*{2}", "", section[-1])
    if len(section) > 1:
        line_text = re.split(r"(?m)^#{1,4}\s+", line_text, maxsplit=1)[0]
    lines = [line.strip() for line in line_text.splitlines()]
    notes = []
    coverage = {}
    for name, pattern in FIELDS.items():
        values = [match[1].strip() for line in lines
                  if (match := re.fullmatch(rf"(?:{pattern})\s*(.*)", line, re.I))]
        valid = any(value and not EMPTY.fullmatch(value) for value in values)
        coverage[name] = valid
        if not valid:
            notes.append(f"missing or empty field: {name}")
        if name == "goal" and len(values) > 1:
            notes.append("provide only one executable goal per draft")
    if PLACEHOLDER.search(line_text):
        notes.append("unresolved placeholder")
    return {
        "path": label,
        "grade": round(100 * sum(coverage.values()) / len(coverage)),
        "ok": not notes,
        "coverage": coverage,
        "notes": notes,
    }


def main(args: list[str]) -> int:
    if len(args) < 2:
        print("Usage: audit_goal_rubric.py <goal-file> [<goal-file> ...]", file=sys.stderr)
        return 2

    reports = []
    for raw in args[1:]:
        path = Path(raw)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            reports.append({"path": str(path), "grade": 0, "ok": False, "coverage": {}, "notes": [str(exc)]})
            continue
        reports.append(evaluate(text, str(path)))

    print(json.dumps(reports, ensure_ascii=False, indent=2))
    return 0 if all(item["ok"] for item in reports) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
