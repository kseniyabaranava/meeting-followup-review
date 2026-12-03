# Release daily · Demo sequence

This sequence uses fictional records and example links. The team message and execution are simulated. No Jira, Confluence, Slack, or email writes are performed in this rehearsal.

## Run it in Codex

1. Install the skill using the [README quick start](../README.md#quick-start).
2. Attach the [synthetic transcript](release-daily-synthetic-transcript.md) to a chat and send the prompt below.
3. Choose **Follow-up with review** if the agent asks for a mode. Answer in the review card if your host provides it. Otherwise reply by number in chat.
4. Ask for the final team copy and the approval package. Compare them with steps 3 and 4 below. For this rehearsal, leave integrations disconnected or explicitly request simulation.

```text
Use $followup-and-requirements in Follow-up with review mode.
Draft an English team follow-up from the attached transcript.
Ask me to resolve consequential gaps before finalizing.
Use fictional destinations and simulate all external actions.
Do not write to external systems or send messages.
```

## 1. Input · A scheduled 15-minute daily

Open the [raw-style transcript](release-daily-synthetic-transcript.md) and ask the skill to draft a follow-up. At 00:01:13–00:02:38, the team corrects “on staging” to “merged” and keeps Wednesday as a calendar hold.

## 2. Organizer review · What needs a decision?

The first image shows the actual Codex card using a shorter fictional release sync. It demonstrates how typing in **Your answer** selects **Other**. The prompts below are for the 61-minute daily.

![Codex review card with a custom organizer answer](codex-followup-review.png)

**Release sync · June 9, 2026**  
**Planned:** 15 min · **Actual:** 61 min

The fix for DEMO-17 is merged. The staging build is still unconfirmed. The report samples had no blockers. The full smoke test is pending.

| Confirm before writing | Options |
|---|---|
| Who updates REQ-12 after Jo reviews the wording? | Alex · Jo · Other |
| Who owns the release decision? | Keep open · Other (name the owner) |
| Keep DEMO-17’s blocker status open until retest? | Yes · No · Other |
| Remind Jo to review REQ-12 on June 10 at 09:00 CEST? | Yes, schedule the DM · No, skip the reminder · Other |

Every question has a free-text field. Typing an answer selects **Other** automatically.

**Try these answers in the card or in chat:**

1. Alex updates REQ-12 after Jo reviews the wording.
2. Other: Confirm the release owner at the next sync. Morgan can deploy but isn’t the approver.
3. Yes, keep the blocker decision open until retest.
4. Yes, schedule Jo’s reminder for June 10, 09:00 CEST.
5. Where multi-select is available, choose **Update DEMO-17**, **Update DEMO-21**, and **Save to Notion**. In the notes field, add: “Keep Wednesday as a calendar hold. Revisit retry at the next Q&A and check for an existing ticket before creating one.”

The choices populate the final copy and proposed actions. They do not execute the package. In a connected workspace, the organizer checks exact targets, recipients and timing before confirming execution.

## 3. Final follow-up · Team copy

This Codex screenshot shows the final output for the 61-minute daily, including the simulated results after approval. The copyable team message and execution log are below.

![Final follow-up and execution log for the 61-minute release daily](codex-release-daily-final.webp)

**Release sync · June 9**

**Release:** Wednesday stays tentative. Morgan will post the deployed staging build. Sam will add it to [DEMO-17](https://jira.example.com/browse/DEMO-17) so Alex can retest. Full smoke is pending.

| Owner | Next step |
|---|---|
| **Alex · QA** | Record smoke results and both timeout checks in [DEMO-21](https://jira.example.com/browse/DEMO-21). Update REQ-12 after Jo reviews the wording. |
| **Jo · Product** | Review [REQ-12](https://confluence.example.com/pages/req-12) before timeout testing. A timeout leaves the request pending. Success requires backend confirmation. |

**Open:** Release approver and whether DEMO-17 blocks shipment. Leave retry out of this run and revisit the separate task at the next Q&A.

## 4. After approval · Execution log

| Destination | Outcome |
|---|---|
| [Jira · DEMO-17 and DEMO-21](https://jira.example.com/browse/DEMO-21) | Updated existing issues with the staging dependency and timeout checks. Added meeting-context comments. |
| [Confluence · REQ-12](https://confluence.example.com/pages/req-12) | Pending Jo’s wording review. No page edit yet. |
| **Slack · DM to Jo** | Scheduled for **June 10, 09:00 CEST**. “Please review the REQ-12 timeout wording before QA starts.” |
| [Notion · Calls and Follow-ups](https://notion.example.com/meetings/release-sync-2026-06-09) | Created the meeting entry with the final text, decisions, links, and execution outcomes. |
| **Delivery to participants** | Draft ready. Channel post or participant email requires approval of the text and recipient list. |

## Optional delivery · Channel or email

Show the final team copy and the exact channel or participant list before asking for approval. Verify the destination, audience, send time and available permissions. After the organizer confirms, send or schedule through the approved integration. Add the post link, scheduled time or verified delivery status to the existing meeting entry. If the integration supports drafts only, record the draft and the remaining manual step. Keep the private execution log in its authorized workspace.
