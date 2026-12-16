# Remediation lab

What makes a fix safe to close? This project tests two parts of that decision. A Linux exercise tightens access to a temporary export and checks that the file still works. An offline Python exercise turns five fictional findings into a work queue and rejects weak closure evidence.

[Linux evidence](examples/permissions.json) · [Triage report](examples/queue.md) · [Change record](docs/change.md) · [Decision guide](docs/decisions.md)

## Run it on Linux

From this folder, use a normal account and Python 3.9 or newer. The default command works offline. It needs no package installation, elevated privileges, scanner, container, or network.

```bash
python3 lab.py
python3 -m unittest discover -s tests -v
```

The first command prints the permission checks and the queue. The second runs the regression suite. For a single exercise, use `python3 lab.py permissions` or `python3 lab.py triage`. The optional `python3 lab.py check` prints distribution, CPU count, architecture, free workspace space, Python version and command availability for local planning. Keep that output private.

## Read the results

| Exercise | Observation | Decision |
| --- | --- | --- |
| Local access | Mode 0644 becomes 0600. After a rollback rehearsal, mode 0600 is restored. | Verify owner access and unchanged content before removing the disposable directory. |
| Prioritization | An exposed 9.8 ranks above an internal 10.0 under the stated assumptions. | Ask who owns each system, whether the evidence applies and which deadlines govern it. |
| Closure | Two changes are marked applied. One follow-up check lacks coverage. | Close one finding. Keep the other four open with specific actions. |

The permission sequence runs against a real file inside a temporary owner-only directory. It does not change an existing file, reconfigure the host or attempt to prove effective access for another user. The CSV exercise uses fictional assets and decisions, not a live assessment or a scanner export. The example output is reproducible from the supplied input.

## Try a counterexample

In a working copy of [the fixture](data/findings.csv), change only the workstation's `covered` value to `yes`. Run `python3 lab.py triage` again. Two rows now qualify for closure because all four evidence checks pass for both. Change `healthy` to `no` on that same workstation and observe the hold. Restore the original fixture before running the reference tests.

## Keep evidence separate

Use [the blank review record](docs/review-template.md) outside this project for real work. Keep system names, raw outputs, screenshots, identifiers, local inventories, tickets, credentials and personal notes out of version control. Inspect every staged file. An ignore list is a convenience, never a privacy guarantee.

## References

- [NIST SP 800-40 Rev. 4](https://csrc.nist.gov/pubs/sp/800/40/r4/final) describes enterprise patch planning and verification.
- [CISA Known Exploited Vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) is one source of evidence about exploitation in the wild.
- [FIRST EPSS](https://www.first.org/epss/using-epss) explains forecasts and their limitations.
- [Tenable credentialed checks](https://docs.tenable.com/nessus/Content/NessusCredentialedChecks.htm) explains how failed coverage changes what a result can establish.
- [Python temporary directories](https://docs.python.org/3/library/tempfile.html#tempfile.TemporaryDirectory) and [file descriptor permissions](https://docs.python.org/3/library/os.html#os.fchmod) are the building blocks of the local exercise.
