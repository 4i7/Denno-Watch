# Repository workflow

Routine, non-destructive research, documentation, metadata, and corpus-maintenance changes may be committed directly to `main` when there is no conflicting concurrent work and no explicit review gate. Use a branch or pull request for destructive, broad, disputed, or explicitly review-required changes.

Keep claims source-backed, preserve uncertainty, prefer primary sources, and update indexes/logs when adding or materially revising incident records.

## Reader-oriented maintenance

For daily knowledge maintenance, prioritize source-backed gaps that affect readers' decisions: data categories and affected periods, direct and downstream exposure, evidence state and units, victim notifications and actionable official advice, secondary abuse, recovery and demonstrated effectiveness of controls. Integrate newly verified facts into the relevant existing sections with citations; do not append generic "supplemental information" sections or invent missing facts. Preserve material corrections and unknowns. Maintain the reader guide at `analysis/citizen-exposure-and-defensive-decisions.md` when authoritative guidance or significant cross-case evidence changes. Keep incident metadata and indexes consistent; the Pages catalog and recent-disclosure list are derived from the Markdown corpus, not manually maintained. Treat keyword results as discovery aids, not victim-rate estimates. Record unresolved research in internal audit notes rather than implying a completed check.

## HTML reader

All public Markdown in root, incidents, analysis, methodology and internal is rendered to stable `site/read/<repository path>.html` at build time. Keep Markdown canonical. Never manually maintain generated HTML or catalog entries. New and revised articles must remain navigable through local HTML links; the Pages workflow validates corpus coverage and link targets. GitHub is an optional source/history link, not the reader's default destination. Public internal audit records are rendered and listed in the automatically generated complete library, but not included in the general search catalog.

## Evidence monitoring

Use the canonical incident metadata and `internal/monitoring/policy.json` plus append-only `internal/monitoring/events.jsonl`. Follow the implemented monitoring section in `methodology/source-monitoring-and-freshness-standard.md`. Do not treat an entire corpus as unconfirmed merely because a daily run did not revisit it. Every new active primary check or incomplete attempt is recorded with its scope and audit path; incomplete attempts never advance `public_record_checked_at`. Prioritize due, missing and blocked cases, and honor material disclosures regardless of schedule. The generated monitoring page/JSON is derived, not canonical. Never rewrite history or invent checks during migration.

## Knowledge review

Follow `methodology/knowledge-review-standard.md` and append only to `reviews/ledger.jsonl`. Derive the full corpus queue from the exact current tree; use `tools/knowledge_review.py` for the same status rules used by Pages. Aim for a complete 72-hour review cycle (plan at least ceil(total public Markdown / 3) complete reviews daily; also handle documents expiring before the next run), not a claim of guaranteed truth. Avoid letting repeated blocked attempts starve the rest of the corpus. A completed current-knowledge review requires actual external evidence and exact Markdown/important dependency blob SHAs. Never migrate legacy source-check dates into review records. Incomplete attempts never advance the last complete review. Keep source monitoring events separate; changes to canonical incident check dates require matching monitoring evidence. Prioritize oldest unreviewed/due documents, persist small completed batches, and report coverage and overdue work honestly.
