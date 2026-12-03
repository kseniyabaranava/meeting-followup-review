# Tasks, scheduling, and execution

Use the tracker for work with a concrete deliverable. Use a personal reminder or calendar entry for a checkpoint. Use scheduled Slack, Teams, Telegram, or email for a message that should reach someone at an agreed time. Keep task due dates and reminder times separate. Verify exact text, target, recipients, date, time and timezone. If the scheduler is unavailable, provide a draft for manual scheduling or use an approved reminder fallback.

## Tracker and documentation

Find existing records by key, parent, topic and expected outcome. Reuse an existing task for matching work. A proposed issue includes project, type, title, source, expected result, acceptance criteria, dependencies and confirmed assignee or due date. For a bug include conditions and expected versus observed behavior. Keep the reporter, executor, approver, and access owner distinct.

After an approved tracker change, verify its ID and fields. Leave the agreed comment with the meeting date and topic, context, decision, owner and deadline where known, and links the audience may open. For a document change, reread the target section, apply the exact agreed edit and verify the resulting revision. Leave a comment at the agreed anchor with what changed and linked work.

## Recover a partial run

Use the meeting occurrence plus a stable action identity to reconcile repeated submissions. Before writing, look up existing records and comments. For simultaneous submissions, use a connector-supported idempotency key or serialize writes for the same occurrence. If neither mechanism is available, prepare drafts for a single authorized executor. Record operation IDs and current status as each action succeeds. On an ambiguous timeout, check for the created record or scheduled message before retrying. Resume only missing steps. If a changed page version or assignee invalidates the approved edit, show the difference for confirmation. Log the outcome and tell the organizer what remains.
