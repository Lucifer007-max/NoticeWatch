# Step 2 — Four-week plan

## Goal

Deliver a small, maintainable first release that monitors BEU's public notification and examination schedule listings, discovers PDF notices, extracts deadline candidates, and alerts subscribers.

This plan is based on the source analysis in [01-understand.md](01-understand.md). It assumes a single monitored university initially and keeps deadline extraction reviewable because BEU PDFs include both text PDFs and scanned/image-based PDFs, with dates in multiple formats.

## What we will build

- A source allowlist for the BEU listing pages, initially `/notification` and `/examination/examination-schedule`.
- A bounded fetcher/parser that extracts notice titles, listing dates, and PDF links, then deduplicates discovered documents.
- A PDF intake pipeline with size/page/time limits, text extraction, optional OCR for scans, and clear handling when extraction fails.
- Deadline candidate extraction supporting English dates and the date conventions observed in BEU notices, including `DD-MM-YYYY`, `DD/MM/YYYY`, and `DD.MM.YYYY`.
- A small persistent store for sources, seen notices, extracted deadlines, and alert state.
- A low-cost notification channel, selected during design, and a simple operator workflow for configuration.
- Automated unit and integration tests, fixtures that are safe to redistribute, and an accuracy report command.
- Container packaging and scheduled automation with logs and failure reporting.

## What we will not build

- A general purpose crawler, URL shortener, or user-controlled arbitrary URL fetch service.
- A production multi-tenant account system, mobile app, or large administrative dashboard.
- A guarantee that OCR or language-model extraction is correct; uncertain deadlines must be labeled for manual review.
- Automatic downloads from unreviewed domains, execution of PDF content, or parsing without resource limits.
- Scraping login-only pages, bypassing anti-bot controls, or sending high-volume alerts.
- Broad multi-university coverage in the first four weeks.

## Weekly schedule and small tasks

### Week 1 — Foundations and source ingestion

1. Confirm BEU notice categories, allowed domains, fetch cadence, and alert audience.
2. Define configuration and data models for sources, notices, and parse outcomes.
3. Implement the allowlisted HTTP fetcher with timeouts, redirect checks, and response-size limits.
4. Parse BEU notification and exam schedule listing pages into normalized notice records.
5. Add URL normalization, stable notice identifiers, and duplicate detection.

### Week 2 — PDF handling and deadline extraction

6. Add bounded PDF validation and text extraction for ordinary PDFs.
7. Add an OCR path for scanned PDFs and clear failure states for unreadable documents.
8. Implement deadline candidate parsing for observed numeric date formats and English date phrases.
9. Store source text spans and confidence/review status with every extracted date.
10. Add fixtures and tests for normal, scanned, malformed, oversized, and corrected/revised notices.

### Week 3 — Alerts and operational interface

11. Select and configure one low-cost alert channel.
12. Implement deduplicated alerts and prevent repeated notifications for unchanged notices.
13. Add configuration and operator commands for listing sources, checking a run, and reviewing uncertain deadlines.
14. Add structured logs and actionable fetch/parse/alert error reporting.
15. Document local setup, privacy boundaries, and failure recovery.

### Week 4 — Hardening and release

16. Add integration tests for a complete listing-to-alert run using local fixtures.
17. Review SSRF, redirect handling, malicious PDFs, resource exhaustion, and secret handling.
18. Add a deadline accuracy command and document its evaluation set and limitations.
19. Package the application in Docker and configure a 30-minute scheduled run.
20. Add nightly failure triage automation, deployment instructions, and a release checklist.

## GitHub issue tracking

The 20 numbered tasks above are intended to become small GitHub issues, grouped by week. Issue creation is pending because the repository has not been attached to this workspace or connected through a Git remote. Once connected, create one issue per numbered task and add the issue numbers here.

| Task | Issue |
| --- | --- |
| 1–20 | Pending repository access |
