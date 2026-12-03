# GitHub Project setup

Proposed display name: **Meeting Follow-up Review**. Proposed repository slug: **meeting-followup-review**. The slug describes the workflow. The display name works across meeting providers and hosts.

Suggested repository description: Turn meeting transcripts into reviewable follow-ups, approve actions, and track changes to tasks, requirements, and a private meeting log.

Link the GitHub Project to the repository. Create views **Delivery path** (group by Stage) and **Status** (board grouped by Status). Create fields Stage, Priority and Verification. Use issue types where available or equivalent labels. An actual bug is filed only when observed.

| Field | Values |
|---|---|
| Stage | Foundation, Review, Integration, Traceability, Pilot, Publication |
| Status | Draft, In review, Ready, Done |
| Priority | P0 release gate, P1 core, P2 improvement |
| Verification | Reviewed locally, Sandbox pending, CI pending, Live pending |

The [backlog](project-backlog.md) uses stable local IDs. On import create real issues first and add them to the Project. Link dependencies and add issue numbers to the PR descriptions. Use closing keywords only when a PR fulfills the linked issue. For retrospective implementation, state that it was captured after local development. Use the local commit references as evidence and do not invent review history. A future validation task remains open until its acceptance checks pass.
