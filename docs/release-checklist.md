# Release checklist

- Confirm repository name, owner, visibility, description and license with the maintainer.
- Review the exact release diff, staged files, included untracked files, and every commit being published. Inspect any attachment and its metadata. Confirm examples use synthetic data.
- Run the local publication check, validate SKILL.md and check project-local skill discovery and rehearse the offline demo, including custom answers, partial success, replay, and retry.
- After publication, enable private vulnerability reporting and available secret protection features. Require the pull request check on the default branch where repository settings support it.
- Reconcile draft work-item IDs with real issue and PR links. Keep local verification separate from CI and live connector verification.
