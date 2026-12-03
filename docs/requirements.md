# Release requirements

The first release is an installable skill. The offline demo simulates execution. Live connector behavior depends on the deployment.

| ID | Priority | Requirement | Acceptance evidence | Task |
|---|---|---|---|---|
| R-01 | P1 | Produce concise follow-up copy in the requested language. | Decisions, actions, owners, agreed deadlines and unresolved questions remain distinguishable. Missing facts are marked. | #1 |
| R-02 | P1 | Offer follow-up only, organizer review and integrations. | A plain request defaults to follow-up only. Explicit choices route to the selected workflow. | #2 |
| R-03 | P1 | Collect organizer choices and a custom answer. Require approval of the exact external-action package. | Other reveals a field. Numbered text replies work. Changing inputs invalidates the displayed package. | #3, #7 |
| R-04 | P1 | Resolve project-specific destinations and available permissions before proposing changes. | Map covers tracker, docs, QA, channels, calendar and private log. Missing write access produces an exact draft. | #4 |
| R-05 | P1 | Review requirements and trace agreed edits to affected artifacts. | Findings show location, impact and proposed fix or question. Verified edits retain links and comments. | #5 |
| R-06 | P1 | Record meeting decisions and verified execution in one private occurrence entry. | Log shows completed, partial and pending actions. Replay does not duplicate work. Retry resumes the missing step. | #5, #6, #7 |
| R-07 | P1 | Provide a synthetic walkthrough and disclose the limits of the demo. | The walkthrough shows inputs, review, final copy and log. It runs offline and uses fictional work items. | #6, #7 |
| R-08 | P0 | Prepare a public-safe, installable release and a reviewable project backlog. | Clean skill discovery passes. Archive, code, Git history and screenshot are inspected. Tasks have traceable requirements, priorities and acceptance criteria. | #8, #9 |
| R-09 | P0 | Verify published CI and sandbox behavior before claiming live integration readiness. | Action run and sandbox results are linked. The sandbox covers partial failure, replay and read-only fallbacks. | #10 |

