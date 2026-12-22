# Meeting Follow-up & Action Review

Turn meeting notes into a follow-up. Review decisions, confirm owners and deadlines, and approve changes to tasks and requirements before they’re applied.

[Try the demo or install the skill](https://github.com/kseniyabaranava/meeting-followup-review/wiki/Getting-Started) · [Read the portfolio case](https://github.com/kseniyabaranava/meeting-followup-review/wiki/Portfolio-Case) · [Product brief](https://github.com/kseniyabaranava/meeting-followup-review/wiki/Product-Brief)

![Codex review card showing a custom answer in the fictional release sync](docs/codex-followup-review.png)

## Retry a missing comment

The organizer approved an issue and a comment. The issue succeeded and the comment failed. Running both actions again risks creating a second issue.

1. From a clean checkout, open `docs/demo.html` in a browser. The demo uses fictional records and needs no account.
2. Select **No**, **Compare counts and required fields** and **Leave open**. Choose **Build final follow-up**, then **Run simulated actions**.
3. At **Partial success**, select **Retry missing comment**. Check that the existing issue was reused.
4. Choose **Replay the same transcript**. The record list should still contain one DEMO-18 issue.

The [activity diagram](docs/meeting-followup-activity-diagram.png) shows where approval precedes action. Keeping a record lets the demo retry one step, but the record stays in one tab. The [Chromium test](scripts/check_demo.cjs) covers that path offline. Connected writes and concurrent retries remain on the [pilot roadmap](https://github.com/kseniyabaranava/meeting-followup-review/issues/34).

## Quick start

1. Download the skill ZIP from [Releases](https://github.com/kseniyabaranava/meeting-followup-review/releases/latest). Extract the complete folder into the project's Codex skill directory at `.agents/skills/followup-and-requirements/`.
2. Run `$followup-and-requirements` and provide the bundled `assets/release-daily-synthetic-transcript.md`. Choose **Follow-up with review** to try organizer questions.
3. For the offline browser demo, download **Source code (zip)** from the release, extract it, and open `docs/demo.html`.

## Documentation

The [Wiki](https://github.com/kseniyabaranava/meeting-followup-review/wiki) covers setup, demo, requirements and the project history. The [Acceptance Record](https://github.com/kseniyabaranava/meeting-followup-review/wiki/Acceptance-Record) records the verified Codex and offline browser paths and the deferred live connector checks.

See the [security policy](SECURITY.md) for private vulnerability reporting and data handling.

## License

[MIT](LICENSE)
