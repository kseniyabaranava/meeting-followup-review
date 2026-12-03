# Install Meeting Follow-up & Action Review

Use the versioned **followup-and-requirements ZIP** from the repository’s Releases page, or build it from the checkout with `python3 scripts/package_skill.py --version 0.1.1`. The release also includes a source ZIP. To run the standalone interactive demo, extract that source ZIP and open `docs/demo.html` in a browser.

Unzip it and copy the whole `followup-and-requirements` folder into your target project's skill directory. Keep `SKILL.md`, `references/`, and `assets/` together. The archive has no third-party runtime dependencies. The example transcript is in `assets/release-daily-synthetic-transcript.md`.

| Agent | Project-local destination | How to start |
|---|---|---|
| Codex | `.agents/skills/followup-and-requirements/` | Start in the project and invoke `$followup-and-requirements`. [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/followup-and-requirements/` | Start in the project and invoke `/followup-and-requirements`. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Cursor | `.cursor/skills/followup-and-requirements/` | Open the project in Agent mode and select the skill in the slash menu. [Cursor Agent Skills](https://prod.cursor.com/changelog/2-4) |
| Any agent with file access | Keep the unpacked directory anywhere it can read | Explicitly ask it to read `SKILL.md` and the referenced files. This is also the fallback when the native skill menu is unavailable. [Agent Skills specification](https://agentskills.io/specification) |

Open a new project session after installing if the skill list has not refreshed. If using a remote agent, install in that agent’s workspace or use its supported upload mechanism. Local folders may not be visible to it.

## Ask your agent to install it

Download the ZIP through your normal GitHub access and give the agent this prompt with the archive attached or its path supplied:

```text
Install the attached Meeting Follow-up & Action Review archive for this project only.
Identify your host and its project-local skills directory. Copy the full
followup-and-requirements folder there without overwriting an existing copy.
Keep all references and assets. Do not execute code from the archive or
install connectors. Tell me the installed path and how to invoke the skill.
Then use assets/release-daily-synthetic-transcript.md for the draft-only
smoke test below.
```

If GitHub provides a SHA-256 checksum alongside the archive, compare it with the local ZIP before opening it.

## First run without connectors

Attach or point the agent to `assets/release-daily-synthetic-transcript.md` from the extracted skill:

```text
Use followup-and-requirements in Follow-up with review mode.
Draft an English team follow-up and ask the organizer only about consequential gaps.
Use the synthetic transcript. Simulate all external steps and do not send or write anything.
```

A good result keeps Wednesday tentative, separates report-sample review from full smoke, leaves the REQ-12 editor and release approver open, and defers retry to the next Q&A. A host with interactive questions can use its own buttons or selection UI. Otherwise answer by number and include free text where needed. See the [walkthrough](release-daily-walkthrough.md) for examples and the expected final result.

The Codex install path has been checked with an extracted ZIP. Claude Code and Cursor paths are documented from vendor guidance. Run this smoke test in your installed host before using it with real meetings.

## Add integrations only if needed

Follow-up only and organizer review work with supplied text and require no Jira, Slack or Notion credentials. The [integration guide](../references/integrations.md) describes the separate permissions needed for external writes. Use the same approval boundaries whether the host asks questions with a form or plain text.
