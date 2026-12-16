# CHG-LAB-01 · Restrict a single access report

**Environment**  Disposable local Linux exercise with invented content. No production approval or customer data is implied.

**Scope and risk**  A report intended for one user has group and other read bits set. If the file were moved into a shared folder, those bits could permit broader access. The lab keeps the containing directory at 0700. No other user is shown to have accessed the file.

**Owner and decision**  The operator owns the test file. In a shared environment the data owner would confirm intended consumers before the change. A downstream job running under a different identity might lose access. Confirm dependencies and obtain approval before any real change.

## Implementation and checks

| Stage | Observed mode | Evidence |
| --- | --- | --- |
| Baseline | 0644 | Synthetic content in a new, private temporary directory |
| Apply | 0600 | Owner can reopen the file. Content digest matches. |
| Rollback rehearsal | 0644 | Original mode and content verified inside the private directory |
| Reapply | 0600 | Mode, owner read and content digest checked again after close |
| Cleanup | Removed | Temporary directory no longer exists |

**Stop conditions**  Abort on mismatched mode, unreadable content, digest change or failed cleanup. The temporary directory context manager attempts cleanup on error. A failure produces a nonzero exit. Never restore permissive access to a real report without a risk decision. The broader mode is rehearsed only on dummy content inside the private directory.

**Evidence**  [Machine-readable result](../examples/permissions.json). The digest lets another operator reproduce the check without storing the report. This tests POSIX mode bits and owner readability. Full authorization review would also consider ACLs, service identities and application behavior.

**Reproduction**  From the lab directory run `python3 lab.py permissions`. No path or hostname input is accepted.
