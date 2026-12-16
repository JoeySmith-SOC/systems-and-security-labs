# Who still needs access?

A reviewer has a role policy, an employment snapshot, application permissions and time-limited approvals. This offline Python exercise compares them as of a fixed date. All six identities and every permission in the fixture are fictional. It never signs in, connects to an external service or changes an account.

## Reproduce the decision

Use Python 3.9 or later. From this folder run

```sh
python3 review.py
python3 -m unittest discover -s tests -v
```

Compare the output with [the review report](examples/review.md) and [the input](data/snapshot.json). The script reads one bundled file and writes to standard output. No installation or cleanup is required.

## What the reviewer sees

Six accounts yield five review rows. Four need investigation. A01 matches. A02 has unexplained export access. A03 still has access after deactivation and needs prompt attention. A04 appears to lack editor access. The owner should check the request before granting it. A05 has an export exception through December 20. A06's approval expired yesterday relative to the snapshot.

A written exception covers one permission through its final date, inclusive. Inactive status takes precedence over every exception. An unknown status, unmapped role, duplicate ID or missing approval reference stops the report so the reviewer can resolve the input problem first.

## Rehearse a follow-up

In a disposable copy, set the review date to 2026-12-21 and rerun the report. A05 moves from approved to expired. Restore the date and repeat the tests. For an authorized change in a real process, retain the decision, accountable owner, completion time and fresh application evidence. Reconcile again before closing.

## Limits

This example assumes one role per identity and a complete application snapshot. It excludes nested groups, delegated access, session state, partial exports and service accounts. It does not validate approval authenticity or grant authority. No customer or employer data was used. The implementation was prepared with AI assistance and tested against the committed example.
