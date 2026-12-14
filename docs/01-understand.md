# Step 1 — Understand the notice sources

## Problem statement

NoticeWatch should watch university and exam notice pages, identify newly posted PDF notices, read relevant deadlines, and send alerts.

## Source analysis

The supplied BEU homepage is `https://beu-bih.ac.in/`. Search-indexed page content identifies `/notification` as the Notification listing, with related categories such as Circular and Downloads. The listing is a numbered table with `Notice Date`, `Notification`, and `Link` columns; rows appear newest first and use a `View` link. An examination-specific listing is also available at `/examination/examination-schedule`. The index date is written day-month-year (for example, `17-11-2026`). The web page itself returned no readable lines in direct page extraction, so details are based on indexed page content.

| Notice page URL / document | How notices are listed | PDF text or scanned | Language | Date format |
| --- | --- | --- | --- | --- |
| [BEU Notification listing](https://beu-bih.ac.in/notification) | Numbered table with notice date, notification title, and `View` link; newest first. Index lists Circular/Notification/Important Links/Downloads/Minutes/Letter categories. | N/A (HTML listing) | English and Hindi labels appear in site header. | `DD-MM-YYYY` on the listing (e.g. `17-11-2026`). |
| [BEU exam schedule listing](https://beu-bih.ac.in/examination/examination-schedule) | Similar table focused on examination schedules. | N/A (HTML listing) | English and Hindi site header. | `DD-MM-YYYY` (e.g. `26-10-2026`). |
| [BEU calendar PDF](https://beu-bih.ac.in/assets/static/doc/calandar%202026.pdf) | Direct PDF URL; one-page document. | Scanned image according to PDF viewer; no extractable text. | Not determined for this specific PDF; visual/OCR inspection needed. | Not determined for this specific PDF; visual/OCR inspection needed. |
| [BEU sample notification PDF](https://beu-bih.ac.in/backend/1794563435131-Letter%20No%202846%20dated%2012-11-2026.pdf) | Linked from the Notification listing (`View`). | Text extractable; includes visual letterhead and handwritten memo/date fields. | Bilingual letterhead (Hindi and English); notice body in English. | Notice memo date `12/11/2026` (`DD/MM/YYYY`); an event date range is `18.11.2026 to 23.11.2026` (`DD.MM.YYYY`). |

For the supplied calendar PDF, the language and date conventions remain pending visual/OCR inspection. No application code has been written as part of this research step.
