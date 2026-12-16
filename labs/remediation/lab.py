"""Local defensive exercises. No network access or third-party requirements."""
import argparse
import csv
from dataclasses import dataclass, fields
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import sys
import tempfile

DATA = Path(__file__).parent / "data" / "findings.csv"
EXP = {"public": 0, "internal": 1, "isolated": 2}
IMPACT = {"critical": 0, "high": 1, "moderate": 2}
ACTIONS = {
    "mitigated": "Keep the exception open. Confirm the fallback control and set a review time.",
    "triage": "Check applicability and confirm the system boundary with its owner.",
    "planned": "Confirm the approved window, backup and service test with the owner.",
}


@dataclass(frozen=True)
class Finding:
    id: str
    system: str
    owner: str
    cvss: Decimal
    exposure: str
    known_exploitation: bool
    impact: str
    change: str
    fresh_check: bool
    covered: bool
    cleared: bool
    healthy: bool

    def priority(self):
        """Illustrative work order at intake. Lower tuples come first."""
        return (not self.known_exploitation, EXP[self.exposure],
                IMPACT[self.impact], -self.cvss, self.id)

    def review(self):
        """A successful change ticket is only one part of closure."""
        if self.change != "applied":
            return self.change.capitalize(), ACTIONS[self.change]
        for ok, action in (
            (self.fresh_check, "Repeat the check after the change."),
            (self.covered, "Restore coverage and repeat the assessment."),
            (self.cleared, "Reopen the change. The finding is still present."),
            (self.healthy, "Escalate service impact and assess rollback."),
        ):
            if not ok:
                return "Hold", action
        return "Verified", "Retain evidence and close the ticket."


def load(path=DATA):
    expect = [f.name for f in fields(Finding)]
    findings, seen = [], set()
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != expect:
            raise ValueError("Unexpected CSV columns")
        for n, row in enumerate(reader, start=2):
            if None in row or not all(row.values()):
                raise ValueError(f"Row {n}: missing or extra values")
            if not re.fullmatch(r"LAB-[0-9]{2,4}", row["id"]) or row["id"] in seen:
                raise ValueError(f"Row {n}: invalid or duplicate finding ID")
            seen.add(row["id"])
            for name in ("owner", "system"):
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 -]{1,59}", row[name]):
                    raise ValueError(f"Row {n}: use a fictional plain-text label")
            if not re.fullmatch(r"(?:[0-9](?:\.[0-9])?|10(?:\.0)?)", row["cvss"]):
                raise ValueError(f"Row {n}: invalid base severity")
            row["cvss"] = Decimal(row["cvss"])
            for name in ("known_exploitation", "fresh_check", "covered", "cleared", "healthy"):
                if row[name] not in ("yes", "no"):
                    raise ValueError(f"Row {n}: set {name} to yes or no")
                row[name] = row[name] == "yes"
            if (row["impact"] not in IMPACT or row["exposure"] not in EXP or
                    row["change"] not in {*ACTIONS, "applied"}):
                raise ValueError(f"Row {n}: unknown category")
            findings.append(Finding(**row))
    if not findings:
        raise ValueError("Empty input cannot establish a clean result")
    return sorted(findings, key=Finding.priority)


def report(rows):
    closed = sum(f.review()[0] == "Verified" for f in rows)
    lines = ["# Remediation review", "", "Synthetic exercise. Intake order is frozen before changes.",
             "", f"**{len(rows)} findings · {closed} verified · {len(rows)-closed} open**", "",
             "| Finding | System | Base | Exposure | Exploited in the wild | Impact | Owner | Decision |",
             "|---|---|---:|---|---|---|---|---|"]
    for f in rows:
        exploited = "Yes" if f.known_exploitation else "Unknown"
        lines.append(f"| {f.id} | {f.system} | {f.cvss:.1f} | {f.exposure} | {exploited} | "
                     f"{f.impact} | {f.owner} | {f.review()[0]} |")
    lines.extend(["", "## Next actions", ""])
    for f in rows:
        lines.append(f"- **{f.id} · {f.owner}** — {f.review()[1]}")
    lines += ["", "Known exploitation refers to outside reporting. It does not establish a local incident.",
              "The example assumes comparable deadlines and no local incident indicators."]
    return "\n".join(lines) + "\n"


def permissions():
    """Restrict one invented export inside a new private temporary directory."""
    if os.name != "posix" or not hasattr(os, "fchmod"):
        raise RuntimeError("Use a Linux or POSIX environment for this exercise")
    payload = b"record,scope\nsample,training-only\n"
    digest = hashlib.sha256(payload).hexdigest()
    with tempfile.TemporaryDirectory(prefix="access-lab-") as td:
        folder = Path(td)
        if stat.S_IMODE(folder.stat().st_mode) != 0o700:
            raise RuntimeError("The temporary directory must be private")
        path = folder / "example.csv"
        steps = []
        with path.open("xb") as output:
            output.write(payload)
            output.flush()

            def apply(label, mode):
                os.fchmod(output.fileno(), mode)
                actual = stat.S_IMODE(os.fstat(output.fileno()).st_mode)
                if actual != mode or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                    raise RuntimeError("Permission or content verification failed")
                steps.append({"step": label, "mode": f"{actual:04o}"})

            apply("Baseline", 0o644)
            apply("Restrict", 0o600)
            apply("Rehearse rollback", 0o644)
            apply("Reapply", 0o600)
        if (stat.S_IMODE(path.stat().st_mode) != 0o600 or
                hashlib.sha256(path.read_bytes()).hexdigest() != digest):
            raise RuntimeError("Final verification failed")
    if folder.exists():
        raise RuntimeError("Cleanup failed")
    return {"exercise": "Disposable synthetic file", "steps": steps, "sha256": digest,
            "owner_read": True, "content_preserved": True, "removed": True}


def preflight():
    """Summarize local readiness without inventorying users, devices or networks."""
    distro = "Unavailable"
    if hasattr(platform, "freedesktop_os_release"):
        try:
            distro = platform.freedesktop_os_release().get("PRETTY_NAME", distro)
        except OSError:
            pass
    return {"os": platform.system(), "distribution": distro,
            "architecture": platform.machine(), "python": platform.python_version(),
            "workspace_free_GiB": shutil.disk_usage(Path.cwd()).free // (1024**3),
            "logical_cpu_count": os.cpu_count(),
            "commands_on_path": {name: bool(shutil.which(name)) for name in
                                 ("git", "gh", "vmware", "virsh", "VBoxManage")}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=["triage", "permissions", "check", "demo"],
                        nargs="?", default="demo")
    which = parser.parse_args().exercise
    try:
        if which == "check":
            print(json.dumps(preflight(), indent=2))
        if which in ("demo", "permissions"):
            print(json.dumps(permissions(), indent=2))
        if which in ("demo", "triage"):
            print(report(load()), end="")
    except (OSError, RuntimeError, ValueError, csv.Error) as exc:
        print(f"Exercise stopped: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
