# Meeting Follow-up & Action Review

Turn meeting notes into a follow-up. Review decisions, confirm owners and deadlines, and approve changes to tasks and requirements before they’re applied.

## Why I built it

I was already writing QA follow-ups, tracking decisions and moving actions into project boards. The hardest part was often at the end of the call: checking whether a ticket already existed, whether someone had accepted the work, or whether a release date was still conditional. I wanted a quick way to confirm those details and see what actually changed afterward.

[Download the skill ZIP](https://github.com/kseniyabaranava/meeting-followup-review/releases/latest) · [Download the repository source ZIP](https://github.com/kseniyabaranava/meeting-followup-review/releases/latest) for the interactive demo. Unzip the source and open `docs/demo.html` in your browser. [Read the complete rehearsal](references/examples.md).

![Codex review card showing Other selected after typing a custom answer](docs/codex-followup-review.png)

[See the full demo](docs/release-daily-walkthrough.md) · [See the answers and final follow-up from this card](docs/codex-review-example.md). The screenshot shows the embedded card in Codex. The linked offline demo is a separate simulation.

## Quick start

[Install in Codex, Claude Code, Cursor or another agent](docs/install.md). For a clean install, use the versioned ZIP with the bundled synthetic transcript.

1. Copy `SKILL.md` and the complete `references/` folder into a skill directory supported by your agent, under the folder name `followup-and-requirements`. For Codex, a project-local install can use `.agents/skills/followup-and-requirements/`.
2. Run `$followup-and-requirements` and provide an approved transcript or meeting note.
3. Pick a mode when setting up the workflow, or ask directly for the result.

| Mode | What happens |
|---|---|
| Follow-up only | Get concise team copy from the input. This is the default for a plain follow-up request. |
| Follow-up with review | Answer organizer questions using buttons or numbered text, with room for a custom answer. |
| Follow-up with integrations | Connect approved tools, find existing work, and review the exact package before any write. Choose buttons or text for organizer review. |

Start with [the guided transcript-to-follow-up demo](docs/release-daily-walkthrough.md#run-it-in-codex). It includes a ready-to-copy prompt, sample organizer answers, and screenshots. Try it without account connections. For a live pilot, use the [project setup](references/project-map.md) and [integration guide](references/integrations.md).

## Project history

See the [release requirements](docs/requirements.md), [project overview](docs/wiki.md), [project backlog and review history](docs/project-backlog.md), and [GitHub Project setup](docs/github-project.md). Work items distinguish retrospective implementation, local verification, and post-publication checks.

## Privacy and verification

The skill package contains instructions and synthetic examples. Data processing depends on your host and integrations. See the [security policy](SECURITY.md) and [release checklist](docs/release-checklist.md).

Run `python3 scripts/check_publication.py` from the repository root. Connector permissions, real writes, and retry behavior still need verification in the deployment environment.

## License

[MIT](LICENSE)
