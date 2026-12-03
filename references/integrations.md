# Integrations and permissions

Use the skill in an existing approved host or equip a dedicated corporate agent with sanctioned connectors, MCP tools or internal APIs. Intake can be manual or triggered by the meeting platform's transcript-ready event. Check connector operations and effective object permissions independently. Store credentials in the host or corporate secret store.

| System | Route and access | Fallback |
|---|---|---|
| Jira | Connector or API with project and issue read access plus create, edit, assign, transition and comment as needed. Archive or delete separately. [Atlassian scopes](https://developer.atlassian.com/cloud/oauth/getting-started/determining-scopes/) | Exact issue draft or patch |
| Confluence | Connector or API with space and page read/write and comment permissions. Check page version and separate archive or delete rights. [Atlassian APIs](https://developer.atlassian.com/platform/forge/apis-reference/product-rest-api-reference/) | Page, section and proposed edit |
| Notion | Share the specific database or pages with the integration. Verify effective audience and read, insert, and update capabilities. [Notion capabilities](https://developers.notion.com/reference/capabilities) | Copy-ready private log entry |
| Trello | Connector or API with board and list access, card write and comment where needed. [Trello API](https://developer.atlassian.com/cloud/trello/rest/) | Board, list and card draft |
| Zephyr / TestRail | Separate QA integration for applicable edition and project, with needed rights to cases, runs and results. Log observed results only. [Zephyr API](https://support.smartbear.com/zephyr/docs/cloud/rest-api/rest-api-overview/) · [TestRail API](https://support.testrail.com/hc/en-us/articles/7077083596436-Introduction-to-the-TestRail-API) | Case or run ID and exact suggested change |
| Slack | Approved sender and channel access. Scheduling is available through the Slack API when the integration exposes it. [Slack scheduling](https://docs.slack.dev/reference/methods/chat.scheduleMessage/) | Draft and send time |
| Teams | Approved sender permissions and channel or chat access. Use a supported client schedule or approved scheduler for deferred delivery. [Microsoft Graph chatMessage](https://learn.microsoft.com/en-us/graph/api/chatmessage-post?view=graph-rest-1.0) | Draft and send time |
| Telegram | Approved bot allowed to send in the destination chat. Use an approved scheduling service for deferred bot messages. [Bot API](https://core.telegram.org/bots/api) | Draft and send time |
| Google / Outlook Calendar | Calendar write access, permitted attendee lookup, invites and reminders. Verify conference-link support. [Google Calendar](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert) · [Microsoft Graph Calendar](https://learn.microsoft.com/en-us/graph/api/user-post-events?view=graph-rest-1.0) | Event details and agenda |
| Gmail / Outlook | Approved mailbox access for drafts and sending. Confirm deferred delivery support or use an approved scheduler. [Gmail drafts](https://developers.google.com/workspace/gmail/api/guides/drafts) · [Microsoft Graph sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0) | Draft, email reminder or manual scheduling |
| Zoom / Teams / Meet | Read access to allowed meeting transcripts. Validate automation availability for the tenant and policy. | Manual transcript upload |

Apply the same permissions check to tools such as Linear, GitHub Issues, SharePoint and internal wikis. Verify actual operations and manual alternatives before the pilot.

## Data handling

The downloaded skill consists of instructions and examples. It has no network code, telemetry, credentials, or background sender. Processing locality depends on the host, model, tools and settings. A local-only workflow uses a local model and local files without network calls. Corporate mode uses organization-approved processing and integrations. Writes to cloud tools send the approved fields to those tools. Verify data retention and effective audience with the administrator. Pass the minimum necessary material and keep raw recordings with the organizer by default.
