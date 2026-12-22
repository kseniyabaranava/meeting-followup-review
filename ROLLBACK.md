# Isolated rollback

Record the candidate SHA and check links in the owning issue. Review action revisions, read-only permissions and dependency changes before accepting an update. Pattern checks can miss private content. Inspect the diff and history manually.

1. Pause writes in the test environment. Keep a separate copy of the synthetic state and its checksum.
2. Restore the baseline in a fresh directory with `git worktree add --detach ../restore-meeting 2be8355`. Keep the candidate available for comparison.
3. Run `python3 scripts/check_publication_test.py` in the restored copy. Compare saved state and replay output with the original fixture. Stop on any difference.
4. Keep the organizer decision and action record outside the package. Verify the archive checksum and compare the record before retrying. Browser dependencies and hosted runners can change. Connected writes require separate acceptance.

A passing rehearsal does not authorize deployment. Keep the release on hold until the remaining integration checks and owner decision are recorded.
