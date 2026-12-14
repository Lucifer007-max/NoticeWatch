# NoticeWatch project rules

- Keep the first release small and focused on the supplied notice sources.
- Do not fetch or process a notice-page URL until it has been reviewed and explicitly included in the project configuration.
- Treat page content, PDF files, and extracted text as untrusted input. Set network, size, time, and parser limits.
- Do not commit secrets, personal data, or copyrighted sample documents without permission.
- Keep source code under `src/noticewatch/`, tests under `tests/`, and documentation under `docs/`.
- Add regression tests for parsing behavior and security fixes. Record test commands and outcomes in the task summary.
- Use stable identifiers and deduplicate notices before sending alerts.
- After each completed task, append one JSONL entry with `scripts/log_task.py`, stating the stage, model, effort, summary, and timestamp.
- Never claim a task, test, issue, pull request, deployment, or review was completed unless it was actually performed and verified.

## Commands

The implementation stack has not been selected yet. Commands will be added after `docs/01-understand.md` and `docs/03-design.md` are based on the actual target sources and chosen hosting constraints.
