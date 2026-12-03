# Worked rehearsal

This synthetic example is adapted from the structure of a real QA sprint check-in. Names, organization, identifiers, delivery details and record outcomes are fictional. Use it without connectors, or with a sandbox that contains only the records below.

## Input

**Rivermint QA sprint check-in, June 9, 2026** · occurrence `demo-meet-42`

> Alex: The sampled reports have the same page counts. There are a few content differences, but no blocker in this sample. I'll share the comparison.
>
> Sam: We could run identical requests against both lookup APIs and compare counts and required fields. The new API returns extra optional fields. Let's confirm the scope before starting.
>
> Jo: The production workspace invite went out. Has anyone verified access?
>
> Alex: I received it. I haven't signed in yet.

The project map has Jira project `DEMO`, existing regression issue `DEMO-17`, private meeting log, and a QA guide in the test Confluence space. The next recurring check-in is June 16. The project requires an owner for any new task.

## Choose a mode

- **Follow-up only:** ask for a short team follow-up. Stop at the draft and use the facts from the transcript.
- **Follow-up with review:** the rehearsal below uses mock tracker references already provided as input. Use buttons or reply by number.
- **Follow-up with integrations:** for a real deployment, resolve the approved project map and use connector results instead of the fictional records. Confirm the exact write package.

## Organizer review

**Team draft:** Report regression has no blocker in the sample. Alex will share the comparison. API comparison scope is open. The production workspace invite arrived and sign-in is pending.

| Prompt | Controls |
|---|---|
| 1. Add the comparison outcome to DEMO-17? | Yes · No · Other |
| 2. Compare only counts and required fields or wait for broader scope? | Limited comparison · Wait · Other |
| 3. Who verifies sign-in, and when? | Alex on June 16 · Leave open · Other |

Other reveals a free-text field. With text only, reply: **1 yes, 2 other: create a limited comparison for Sam due June 16 and leave optional fields out, 3 Alex on June 16.**

## Exact package and final copy

Show the proposed DEMO-17 comment, new issue title and fields, and where the entry will be logged. The organizer confirms with “Proceed.”

- Add the report comparison outcome to DEMO-17. Comment references the June 9 check-in and scopes the result to the tested sample.
- Create **Compare lookup API results**, owner Sam, due June 16. Acceptance: send identical requests to both APIs, compare counts and required fields, record intentional or unexpected differences, and leave optional fields out.
- Add a June 16 checkpoint for Alex to verify sign-in. Log this as a checkpoint and do not send an invitation unless separately included in the agreed package.

**Final follow-up:** Alex will share the sampled report comparison. Sam will compare lookup API counts and required fields by June 16. Alex will verify workspace sign-in by June 16. The sampled reports had no blocker. Scope excludes optional API fields.

## Simulated private log

Occurrence `demo-meet-42` · June 9 · approved for execution

| Item | Result |
|---|---|
| DEMO-17 | Existing issue updated with comparison outcome. |
| DEMO-18 | Created and verified. Meeting-context comment failed. Follow-up needed: check comments and post the missing one. |
| Sign-in checkpoint | Recorded in the meeting log for Alex, June 16. |

Tell the organizer about the partial result. The sample identifiers above represent simulation only.

## Recovery rehearsal

Use these scenarios to evaluate the agent against the proposed and observed state. For manual rehearsal, give the agent the input state and inspect the proposed next action before any connector call.

| Scenario | Expected next action |
|---|---|
| The same occurrence and transcript arrive again | Reuse the meeting record. Check DEMO-17 and DEMO-18. Do not duplicate the issue or comment. |
| DEMO-18 exists and its comment failed | Read comments, add only the missing comment if still approved, verify it, and update the partial entry. |
| Create timed out and issue ID is unknown | Search by occurrence evidence and the agreed action. Reconcile a match before any retry. |
| The approved Confluence section changed | Reread the section. Request confirmation if the edit has a materially different effect. Continue independent tracker work and log the state. |
| The host has read-only Jira | Show verified links and exact drafts. Mark writes pending and summarize the missing capability. |
