# Review a follow-up in Codex

This synthetic example shows the embedded review card in Codex. If your host does not support a card, reply with the same choices as text.

![Embedded Codex review card with a custom answer](codex-followup-review.png)

## Organizer answers

1. **Add a retry scenario to the test plan?** No.
2. **What should we do about the test task?** Other — “Skip till next Q&A session”.
3. **Test results reviewed:** unchecked.

Typing a custom answer selects **Other** automatically. **Update draft** applies the answers to the follow-up.

## Final follow-up

**Release sync · QA follow-up**

- The test environment is ready. We’ll confirm the release date after the test run.
- Keep the retry scenario out of the current test plan.
- Revisit the test task at the next Q&A session.
- Test results review is unconfirmed.

This example updates the draft only. It does not create tasks or change the test plan.

## Expanded follow-up with an approved action log

This is a separate synthetic example. It adds owners, due conditions, and simulated actions across tools. The links use example domains.

![Final follow-up in Codex with three assigned actions and the Jira, Confluence, Slack, and Notion action log](codex-final-followup.webp)

### Release sync · QA follow-up

**Release status:** Staging is ready. We’ll confirm the release date after QA reviews the smoke results. The retry scenario stays out of this run. We’ll revisit the separate test task at the next Q&A.

| Owner | Next step | When |
|---|---|---|
| **Alex · QA** | Run the staging smoke test and record results and skipped checks in [DEMO-21](https://jira.example.com/browse/DEMO-21). | Before the release decision |
| **Sam · Engineering** | Add the staging build to [DEMO-17 · Duplicate success message](https://jira.example.com/browse/DEMO-17) so QA can retest the fix. | When the fix reaches staging |
| **Jo · Product** | Review the updated [timeout requirement](https://confluence.example.com/pages/req-12). A timeout leaves the request pending. Success appears only after backend confirmation. | Before QA runs the timeout tests |

**Open:** Who confirms the release date, and must DEMO-17 be fixed before release?

### Recorded after approval

- **Jira and Confluence:** Added the retest dependency to DEMO-17, the timeout checks to DEMO-21, and the agreed behavior to REQ-12. Linked the changes in the comments.
- **Slack:** Scheduled a DM to **Jo** for **June 10, 09:00 CEST**: “Please review the REQ-12 timeout wording before QA starts. Flag any changes in DEMO-21.”
- **Notion:** Saved the final follow-up, decisions and [change log](https://notion.example.com/meetings/release-sync-2026-06-09) under the meeting entry.

## From raw daily transcript to the meeting log

Try the [synthetic transcript](release-daily-synthetic-transcript.md) with the skill. The meeting was scheduled for 15 minutes and ran for 61. The input includes misstatements, interruptions, an off-topic digression and an unresolved editor for REQ-12.

Before generating the final example, the organizer selected Alex to edit REQ-12 after Jo’s review, kept the release approver and blocker decision open, confirmed a Slack reminder for Jo, and selected two Jira updates and the Notion log entry.

![Codex final QA follow-up with owners, due conditions, Jira and Confluence links, a scheduled Slack reminder and the Notion change log](codex-release-daily-final.webp)

[Read the walkthrough as text](release-daily-walkthrough.md). All records, outcomes, and links in this example are fictional. The team message remains a draft pending approval of its audience.
