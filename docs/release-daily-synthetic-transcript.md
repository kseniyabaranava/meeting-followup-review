# Daily stand-up that became a release sync

**Date:** June 9, 2026  
**Timezone:** Europe/Paris  
**Scheduled:** 09:00–09:15  
**Actual:** 09:00–10:01  
**Participants:** Jo (Product, organizer), Alex (QA), Sam (Engineering), Morgan (Release Engineering)

Fictional excerpt in the style of an automated transcript. Timecodes show elapsed meeting time and may jump where the recording has no useful speech.

## Transcript

**00:00:00 · Jo:** Morning. Uh, we’ve got the usual fifteen. Updates and blockers. I have the release thing open, but if that’s going to take— yeah, we can do that after.

**00:00:12 · Sam:** Am I on mute?

**00:00:14 · Alex:** We can hear you now.

**00:00:19 · Morgan:** My calendar says this is room two, by the way. I found out by walking into somebody else’s meeting.

**00:00:27 · Jo:** That explains why there were six people in there. Anyway, Alex?

**00:00:41 · Alex:** Yeah, so I’ve got the, the report samples from yesterday. Page counts match on the ones I looked at. A couple of text differences. I wouldn’t say the whole thing passed. I can put the comparison in DEMO-21? Is that the smoke one?

**00:01:13 · Sam:** I think so. Seventeen is the double success message. I pushed a fix last night, it should be on staging—

**00:01:32 · Morgan:** Sorry, pushed where? I deployed two fourteen before I left. Is the fix two fifteen?

**00:01:41 · Sam:** Uh, yeah. Sorry, merged. I didn’t deploy it.

**00:02:20 · Jo:** Right. Merged, not on staging yet. Um, can we keep Wednesday for release or is that—

**00:02:38 · Morgan:** It’s possible, if we get the QA result and somebody says go. It’s a hold in my calendar. I can do the deploy. I’m not signing off on it.

**00:03:16 · Alex:** I can start regular smoke when the right build’s there. Oh, my workspace invite came through. I haven’t, um, I haven’t actually tried signing in.

**00:03:42 · Morgan:** Hang on, I’ll open the calendar. It’s loading.

**00:05:21 · Jo:** Can you see the Wednesday hold on yours? Mine’s not showing the room.

**00:06:36 · Morgan:** Yeah, got it now.

**00:06:43 · Jo:** Anything else for the daily?

**00:06:49 · Sam:** There’s one thing, sorry. This changes the test. On timeout it says show an error, but what we built, it just stays pending. Which one do we want?

**00:07:20 · Alex:** Yesterday I read that as “show success if retry works.” Am I mixing two tickets?

**00:08:02 · Jo:** Possibly. Let me pull up the release spec. It’s, uh, REQ-12. There’s the support note as well. If we’re changing the behaviour it goes in the spec.

**00:08:39 · Alex:** Are you sharing? I can still see the calendar.

**00:08:42 · Jo:** Wrong window. One sec.

**00:08:50 · Sam:** Too many tabs?

**00:08:53 · Jo:** I’d rather not count them. Can you see the spec now?

**00:08:56 · Alex:** Yep. It says “show an error” under timeout. That’s the line I meant.

**00:09:08 · Jo:** One sec, I’ll share the spec. Can you see my screen?

**00:09:19 · Alex:** Yep. Scroll down a bit. No, the section just above that.

**00:10:34 · Sam:** Okay, that’s the one. I’ll share my side for a second.

**00:10:40 · Sam:** So this is what we have now. Timeout just means we haven’t heard back. The backend can still confirm after that. If they can submit again straight away that’s a— sorry, that’s a different problem. Are we doing retry in this as well?

**00:11:37 · Jo:** No, separate. For this release, leave it pending if it times out. Wait, just to be clear, success is only after the backend confirms.

**00:12:14 · Alex:** Okay, two checks then. Timeout and nothing comes back, timeout and it confirms later. I’ll add both to DEMO-21. No retry in this run.

**00:12:33 · Alex:** Give me a second. I’m pulling up the smoke ticket.

**00:13:32 · Alex:** Yeah, DEMO-21. Found it.

**00:13:40 · Morgan:** Sorry, we’re almost at fifteen. Do people have time for the deployment question now?

**00:14:02 · Jo:** I do. Let’s stay for that and the bug because they affect the release. Anyone who needs to go can drop.

**00:14:20 · Jo:** That’s my doorbell. The courier’s finally here. I’ll be back in three minutes. Morgan, can you keep the room open?

**00:14:31 · Morgan:** Yep. I’ll, uh, get the deployment page.

**00:14:47 · Sam:** I told a courier I was on a call once. He said, “So am I,” and handed me the parcel.

**00:15:03 · Alex:** At least yours turns up. Mine sent me a picture of a door that wasn’t even on my street.

**00:15:29 · Morgan:** Was it the same colour, at least?

**00:15:36 · Alex:** Not even close. I spent ten minutes looking at doors on Street View.

**00:15:49 · Sam:** Mine started putting everything behind the bins.

**00:16:10 · Alex:** Oh, that’s where ours goes when it rains. Very helpful.

**00:16:36 · Morgan:** Hang on, I’ve got the deployment page now.

**00:16:48 · Sam:** Did Jo say which build we were looking at?

**00:16:55 · Morgan:** We’re still finding out. I have the deployment page open. Let’s wait for Jo before we settle the release bits.

**00:17:22 · Jo:** Back. Did I miss anything I actually need to write down?

**00:17:30 · Alex:** Just a delivery review. On the release, we’re where we left it: the fix is merged, and we still need the actual staging build.

**00:17:42 · Jo:** Great. Sam, do you have the build number or only the commit?

**00:18:04 · Sam:** I can show you the list if I can find the right tab.

**00:19:04 · Morgan:** Can you scroll back up? I missed the last line.

**00:19:25 · Sam:** I found a build. I can stick it on DEMO-17 once Morgan says that’s actually the one on staging.

**00:19:42 · Morgan:** Yeah. I’ll post what got deployed in the release channel. Don’t put 215 in there yet. I might pick up the config fix too and then it’ll be a different build.

**00:20:05 · Morgan:** Wait, let me put staging next to the builds. This one’s yesterday.

**00:21:29 · Sam:** Can you expand that row? I can’t see the end of the number.

**00:23:03 · Morgan:** Yeah, give me a minute. It’s refreshing again.

**00:23:11 · Alex:** I can put a note on seventeen now that we’re waiting on staging. Then I’ll rerun the duplicate— the message check and record what happened. Two messages from the same request isn’t the same as a second message after you click again.

**00:23:40 · Alex:** I’ll share my browser. Watch the top right when I click.

**00:24:18 · Sam:** I saw one toast. Was there another?

**00:25:10 · Alex:** Hang on, it went away. I’ll do it again.

**00:27:42 · Morgan:** Could you leave the network tab open for the next one?

**00:27:50 · Jo:** Does that make DEMO-17 a release blocker?

**00:28:04 · Sam:** If it’s just the two messages from one request, probably no. If the thing actually ran twice, then, yeah, different story.

**00:28:30 · Alex:** I can’t tell from that clip. [inaudible] Leave it open till we retest.

**00:28:56 · Sam:** Let me pull the logs. What time was that click?

**00:30:01 · Alex:** A minute ago? Wait, the request ID might still be on screen.

**00:31:48 · Sam:** [inaudible] I’m still filtering it. Can you send me the ID?

**00:34:07 · Jo:** Okay, let’s come back to this. I’ve got the spec open again.

**00:34:15 · Jo:** I can review the REQ-12 bit before you run the timeout checks. Can someone nudge me in the morning? Tomorrow, I mean. I’ve got another call first thing.

**00:34:34 · Morgan:** Slack?

**00:34:37 · Jo:** Yeah, DM me. Around nine is fine.

**00:35:02 · Alex:** I’ll draft it and send it to you. Am I editing the page too, or is somebody already in that section?

**00:35:15 · Jo:** Send me the wording first. I’ll read it. I don’t know who’s in the page right now.

**00:35:23 · Alex:** Okay. Whoever makes the edit can link DEMO-21 in the comment.

**00:35:26 · Jo:** One sec, I’ll put the support note next to it.

**00:36:44 · Alex:** Wait, which one am I looking at now?

**00:38:00 · Jo:** Right is the spec. Yeah, that’s the paragraph.

**00:38:08 · Sam:** Should I open a ticket for retry? I can do it now.

**00:38:29 · Jo:** I thought there was one already, in the backlog? Or maybe that was for the other retry. Actually, leave it till next Q&A. See what’s there before we open anything.

**00:38:56 · Sam:** I’ll search. Was it retry or resubmit in the title?

**00:39:55 · Sam:** I’m getting a bunch of old stuff. I’ll leave it for now.

**00:40:03 · Alex:** I have a question.

**00:40:05 · Jo:** Go ahead.

**00:40:08 · Alex:** Sorry, unrelated. Is the coffee machine actually fixed?

**00:40:11 · Sam:** It makes something. I’m not sure I’d call it coffee.

**00:40:17 · Jo:** Okay, unofficial coffee status is “needs validation.” Back to release sign-off.

**00:40:25 · Morgan:** Let me find the release checklist. I’ve got the wrong sprint open.

**00:42:15 · Jo:** Is it under the release page or the team page?

**00:43:11 · Morgan:** Got it. Can you see that row?

**00:43:19 · Morgan:** There’s a checklist thing for smoke sign-off. It’s assigned to, uh [name unclear], the old release owner, I think. Don’t move it yet. We haven’t said who’s making the call.

**00:43:45 · Jo:** Open the comments for a second. I want to see when that was added.

**00:45:22 · Morgan:** I’m going back one. It jumped when I clicked.

**00:48:04 · Alex:** Before we close this, can I just check one thing?

**00:48:12 · Alex:** Just so nobody puts smoke passed in the notes. That’s not done. I looked at the report samples. I’ll write down what I checked and what I skipped.

**00:48:40 · Alex:** I have the two samples here. I’ll put them side by side.

**00:51:09 · Sam:** I can’t read the right-hand one. Can you zoom in?

**00:53:06 · Morgan:** Hang on, I’m checking the deployment note on my other screen.

**00:55:16 · Jo:** Okay. I need to go in a minute. Where are we?

**00:55:25 · Jo:** We should, uh, wrap. Alex, you’ve got smoke. Wednesday is still a hold. Was there another staging thing we said?

**00:55:38 · Sam:** The actual build number. I can put that in the bug when Morgan posts.

**00:55:48 · Jo:** Right. Send me the draft. I’ll have a look.

**00:55:52 · Jo:** Wait, let me check my notes.

**00:57:00 · Sam:** Anything else before we drop?

**00:57:08 · Alex:** And the retry, leave that out. Ticket too, till Q&A. Can we put the follow-up in the meeting log? And like, what we actually changed, so we don’t have the same conversation next time.

**00:57:30 · Jo:** Yeah, private log. Don’t attach the recording. Let me see it first though, the Jira and spec bits.

**00:58:00 · Morgan:** Do you need the recording link in there?

**00:58:12 · Jo:** No, just the follow-up. Send the draft to me first.

**00:59:37 · Alex:** One sec, I’m making a note of the ticket numbers.

**01:00:39 · Sam:** Okay, I think that’s me.

**01:00:47 · Morgan:** I’ll check the deployment now. Jo, I’ll keep Wednesday tentative.

**01:01:03 · Jo:** Thanks. That’s it.
