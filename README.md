# NoticeWatch

NoticeWatch is a small project for monitoring university and exam notice pages, discovering new PDF notices, extracting deadlines, and sending alerts.

## Project status

This repository currently contains project setup only. Before implementation, supply the notice page URLs so their listing formats, PDF types, languages, and date conventions can be documented in [`docs/01-understand.md`](docs/01-understand.md).

## Layout

- `docs/` — research, plan, design, review, deployment, and automation notes
- `evidence/` — append-only task log and final evidence summary
- `samples/` — small, permitted sample PDFs for reader tests
- `src/noticewatch/` — application package (to be implemented)
- `tests/` — automated tests
- `scripts/log_task.py` — append a stage/model/effort entry to the task log

## Record a task

After completing a task, append its evidence entry:

```sh
python3 scripts/log_task.py --stage setup --model "coding model" --effort medium --summary "Created initial project structure"
```

Use the model and effort actually assigned/used for the work. The logger writes one JSON object per line to `evidence/log.jsonl`.

## Development

Development and test commands will be documented in `AGENTS.md` once the architecture and tooling are selected.
