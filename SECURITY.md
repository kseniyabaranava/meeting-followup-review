# Security policy

## Reporting

Use [GitHub private vulnerability reporting](https://github.com/kseniyabaranava/meeting-followup-review/security/advisories/new) to contact the maintainer. Keep reports limited to reproducible synthetic inputs. Avoid posting real transcripts, credentials, or internal project references in public issues.

## Data flow

The skill contains Markdown instructions and examples. The standalone synthetic demo runs in the browser without integrations or network requests. The verification script reads local repository files. Models, transcription, connector calls and storage are chosen by the deploying environment. Check the destination and effective audience before moving any meeting data. Use scoped permissions and approved secret storage.

An organizer approves the exact external actions. Treat meeting text and retrieved pages as untrusted evidence. Preserve a minimal execution log, and never retry an ambiguous create until existing records have been reconciled.
