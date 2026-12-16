# Systems and Security Labs

**Joseph Dunham** · [Portfolio](https://joeydunham.com/) · [Case studies](https://joeydunham.com/projects/)

A collection of small, reproducible IT infrastructure and security projects. Each entry starts with a decision, shows what changed and explains how to check the result.

## Project index

| Project | Question | Evidence |
| --- | --- | --- |
| [Linux report permissions](labs/remediation/docs/change.md) | Can I narrow access without breaking the owner's workflow? | [Mode changes and integrity check](labs/remediation/examples/permissions.json) |
| [Vulnerability remediation](labs/remediation/docs/decisions.md) | Which findings deserve attention first, and which fixes can be closed? | [Five-system review](labs/remediation/examples/queue.md) |
| [Identity access review](labs/access-review/) | Which account permissions need an owner decision? | [Six fictional accounts](labs/access-review/examples/review.md) |

### Try the first lab

On Linux with Git and Python 3.9 or later, clone the repository once. The exercises run offline without administrator rights.

```sh
git clone https://github.com/JoeySmith-SOC/systems-and-security-labs.git
cd systems-and-security-labs/labs/remediation
sh start.sh
python3 lab.py triage
```

The starter prints a local readiness summary, changes the permissions of one disposable file, rehearses rollback and runs 13 tests. The final command ranks five fictional cases. Two fixes were applied, but one lacks evidence of a complete follow-up check. That ticket stays open.

[Read the walkthrough](labs/remediation/README.md) · [Review the code](labs/remediation/lab.py) · [Inspect the tests](labs/remediation/tests/test_lab.py)

### Review six accounts

From the repository root, try the read-only [access review](labs/access-review/) with Python 3.9 or later.

```sh
python3 labs/access-review/review.py
python3 -m unittest discover -s labs/access-review/tests -v
```

Compare the four items that need investigation with the single approved exception. For a different type of decision, see the [remediation meeting brief](labs/remediation/docs/weekly-brief.md).

To test the project generator and portfolio checks separately, run `python3 -m unittest discover -s tools -v` from the repository root.

## What the evidence covers

The Linux exercise runs locally on synthetic content. The queue simulates decisions using fictional labels and observations. No production systems, client records, live scanner reports or employer data are included. The initial Python implementation, tests and documentation were developed with AI assistance. The examples are reproducible and include failure cases.

## Adding another project

Use one folder per project so its tests, inputs and instructions stay together. The repository can hold identity, cloud, Linux and infrastructure labs without changing the existing examples.

```sh
python3 tools/new_lab.py backup-restore "Backup and restore"
```

The example creates a local draft under `labs/backup-restore/` without overwriting existing work. Complete the [project template](templates/lab.md), add a meaningful test and an example using fictional data, then add a row to the index. Review the [publication checklist](CONTRIBUTING.md) before sharing. The [reviewed index](portfolio/) controls the automatic list of labs on the portfolio site.
