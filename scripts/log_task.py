#!/usr/bin/env python3
"""Append a single task record to evidence/log.jsonl."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOG_PATH = ROOT / "evidence" / "log.jsonl"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, help="Workflow stage, e.g. setup or understand")
    parser.add_argument("--model", required=True, help="Model name or assigned model class")
    parser.add_argument("--effort", required=True, help="Reasoning effort used, e.g. medium or high")
    parser.add_argument("--summary", required=True, help="Short description of completed work")
    args = parser.parse_args()

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "stage": args.stage,
        "model": args.model,
        "effort": args.effort,
        "summary": args.summary,
    }
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as log_file:
        log_file.write(json.dumps(entry, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
