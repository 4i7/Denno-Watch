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

Follow `methodology/knowledge-review-standard.md`, `reviews/policy.json`, and append only to `reviews/ledger.jsonl`. Derive the full corpus queue from the exact current tree and use `tools/knowledge_review.py` for the same rules as Pages. Use risk-based review intervals, not a universal cadence or daily quota. Material corrections, changed evidence or advice, and decision-relevant gaps outrank routine freshness checks. Complete current-knowledge reviews require actual external evidence, explicit counterevidence/applicability checks, and exact Markdown/important dependency blob SHAs. Never migrate legacy check dates or advance completion on partial work. Combine source monitoring and knowledge review when their distinct requirements are both met; otherwise retain separate evidence and dates. Do not let blocked retries or routine checks crowd out new threats or the initial review of older materials. Record actual gaps, retry reasons, and due backlog. Treat review counts as maintenance diagnostics, not success metrics.

## Decision utility and counterevidence

Prioritize changes that help readers understand risk, compare realistic defenses, evaluate limits and verify implementation. Seek contradictory evidence and meaningful successful or partially successful defensive outcomes (prevention, detection, containment, recoverability), including examples that challenge the project's own hypotheses. Record observed outcomes and evidence boundaries, not promotional claims or inferred success from lack of public breaches. Integrate them into existing case and analysis documents; non-incident defense observations belong in analysis, not incident counts. Avoid duplicate articles, generic summaries and forced new trends. State uncertainty and preserve historical snapshots. Follow the reporting standard for evidence and selection.
