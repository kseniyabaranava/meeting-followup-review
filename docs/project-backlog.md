# Issues and pull request drafts

See [release requirements and import order](requirements.md). Import issues and add them to the Project first. Use the PR drafts only once the real issue IDs are available.

Issues MF-01–MF-07, MF-09 and MF-10 document local implementation retrospectively. MF-08 is future work. No GitHub IDs have been assigned.

## MF-01 — Build the first follow-up

Requirement IDs: R-01.

Local implementation commit: `f91bcfe`.

- Type: Task · Stage: Foundation · Priority: P1 · Depends on: —
- Requirement: Summarize meeting input with decisions, actions, and open questions.
- Acceptance criteria: Team copy identifies owner and deadline when confirmed; proposals remain separate.
- Evidence: SKILL.md, README.md
- Verification: Compare the team draft with the worked-example transcript.

### Pull request draft

**Title:** Build the first follow-up
**Scope:** SKILL.md, README.md
**Issue:** MF-01. Replace with the real issue link before submission.
**Verification:** Compare the team draft with the worked-example transcript.

## MF-02 — Add organizer approval and custom answers

Requirement IDs: R-03.

Local implementation commit: `86ecc6f`.

- Type: Task · Stage: Review · Priority: P1 · Depends on: MF-01
- Requirement: Show the proposed operations and collect organizer input before writing.
- Acceptance criteria: Every choice supports a custom answer; plain text works; approval applies to the exact package.
- Evidence: references/after-call.md
- Verification: Rehearse predefined and custom answers, including a changed assignee.

### Pull request draft

**Title:** Add organizer approval and custom answers
**Scope:** references/after-call.md
**Issue:** MF-02. Replace with the real issue link before submission.
**Verification:** Rehearse predefined and custom answers, including a changed assignee.

## MF-03 — Map destinations and access

Requirement IDs: R-04.

Local implementation commit: `6981e16`.

- Type: Task · Stage: Integration · Priority: P1 · Depends on: MF-01
- Requirement: Locate actual tracker projects, docs, QA tools, calendars and the private log.
- Acceptance criteria: Map records permissions by operation, preserves a manual fallback, and describes local versus corporate processing.
- Evidence: references/project-map.md, references/integrations.md
- Verification: Walk through read-only Jira and unsupported scheduling.

### Pull request draft

**Title:** Map destinations and access
**Scope:** references/project-map.md, references/integrations.md
**Issue:** MF-03. Replace with the real issue link before submission.
**Verification:** Walk through read-only Jira and unsupported scheduling.

## MF-04 — Trace requirements and recover partial writes

Requirement IDs: R-05, R-06.

Local implementation commit: `1a4475a`.

- Type: Task · Stage: Traceability · Priority: P1 · Depends on: MF-02, MF-03
- Requirement: Review affected artifacts, verify writes, and reconcile duplicates.
- Acceptance criteria: Each change is tied to a source; logging separates proposed and executed changes; a failed comment can resume without recreating the issue.
- Evidence: references/review.md, references/actions.md
- Verification: Rehearse duplicate input, ambiguous timeout and competing page edits.

### Pull request draft

**Title:** Trace requirements and recover partial writes
**Scope:** references/review.md, references/actions.md
**Issue:** MF-04. Replace with the real issue link before submission.
**Verification:** Rehearse duplicate input, ambiguous timeout and competing page edits.

## MF-05 — Document the archive pilot and synthetic rehearsal

Requirement IDs: R-06, R-07.

Local implementation commit: `f29f3a8`.

- Type: Task · Stage: Pilot · Priority: P1 · Depends on: MF-04
- Requirement: Show a complete example from transcript to log and preserve the private pilot boundary.
- Acceptance criteria: Source facts and proposals are distinguishable; demo contains only synthetic data; partial success is visible.
- Evidence: references/examples.md, docs/wiki.md
- Verification: Verify the sample can be followed using text alone.

### Pull request draft

**Title:** Document the archive pilot and synthetic rehearsal
**Scope:** references/examples.md, docs/wiki.md
**Issue:** MF-05. Replace with the real issue link before submission.
**Verification:** Verify the sample can be followed using text alone.

## MF-06 — Add security policy and PR validation

Requirement IDs: R-08.

Local implementation commit: `d0d1719`.

- Type: Task · Stage: Publication · Priority: P0 · Depends on: MF-05
- Requirement: Check the public candidate and make review repeatable.
- Acceptance criteria: Security and contribution paths are documented; PR checks are read-only; publication checks flag obvious private paths and broken links.
- Evidence: SECURITY.md, CONTRIBUTING.md, scripts/check_publication.py, .github/workflows/
- Verification: Run the local checker and verify a deliberate unsafe fixture is rejected.

### Pull request draft

**Title:** Add security policy and PR validation
**Scope:** SECURITY.md, CONTRIBUTING.md, scripts/check_publication.py, .github/workflows/
**Issue:** MF-06. Replace with the real issue link before submission.
**Verification:** Run the local checker and verify a deliberate unsafe fixture is rejected.

## MF-07 — Prepare GitHub Project, issues and PR mapping

Requirement IDs: R-08.

- Type: Task · Stage: Publication · Priority: P0 · Depends on: MF-01–MF-06
- Requirement: Make the development path inspectable by stage, type, priority and dependency.
- Acceptance criteria: Each implementation issue has criteria, evidence and a matching PR draft; local IDs can map to GitHub issue numbers.
- Evidence: docs/github-project.md, docs/project-backlog.md, .github/ISSUE_TEMPLATE/
- Verification: Review dependency order and cross-reference every issue to its PR.

### Pull request draft

**Title:** Prepare GitHub Project, issues and PR mapping
**Scope:** docs/github-project.md, docs/project-backlog.md, .github/ISSUE_TEMPLATE/
**Issue:** MF-07. Replace with the real issue link before submission.
**Verification:** Review dependency order and cross-reference every issue to its PR.

## MF-10 — Let users choose the follow-up workflow

Requirement IDs: R-02.

- Type: Task · Stage: Foundation · Priority: P1 · Depends on: MF-01, MF-02, MF-03
- Requirement: Offer follow-up only, review, and integrations as distinct entry points.
- Acceptance criteria: Plain requests default to draft-only; review works with buttons or text and a custom answer; integrations retain separate approval before external writes.
- Evidence: SKILL.md, README.md, references/examples.md.
- Verification: Check that the README, skill instructions and rehearsal describe the same three paths.

### Pull request draft

**Title:** Offer three follow-up modes at setup
**Scope:** Entry-point instructions, quick start and worked rehearsal.
**Issue:** MF-10. Replace with the real issue link before submission.
**Verification:** Trace a plain follow-up request and each explicit mode to the expected workflow.

## MF-08 — Verify the published release and sandbox recovery

Requirement IDs: R-09.

- Type: Task · Stage: Publication · Priority: P0 · Depends on: MF-06, MF-07
- Requirement: Validate a clean install, GitHub checks and sandbox execution before claiming production readiness.
- Acceptance criteria: Clean installation passes; duplicate input generates no duplicate issue; partial failure resumes and is logged; real runner status is linked.
- Evidence: Future verification report in docs/
- Verification: Run after the repository and sandbox are provisioned.

### Pull request draft

**Title:** Verify the published release and sandbox recovery
**Scope:** Future verification report in docs/
**Issue:** MF-08. Replace with the real issue link before submission.
**Verification:** Run after the repository and sandbox are provisioned.


## MF-09 — Demonstrate organizer review and recovery offline

Requirement IDs: R-03, R-06, R-07.

- Type: Task · Stage: Pilot · Priority: P1 · Depends on: MF-05
- Requirement: Show the workflow from an editable review to a private meeting log using synthetic data.
- Acceptance criteria: Other reveals a custom field, edits invalidate an approval preview, replay reuses the issue, and retry adds only its missing comment.
- Evidence: [Offline demo](demo.html), [README preview](demo.png).
- Verification: Browser rehearsal covered custom input, partial success, retry, replay, stale approval, narrow layout, and zero network requests.

### Pull request draft

**Title:** Demo organizer review and recovery offline
**Scope:** README and the self-contained demo with a synthetic screenshot.
**Issue:** MF-09. Replace with the real issue link before submission.
**Verification:** Run both the limited comparison and waiting paths and confirm the log outcomes.
