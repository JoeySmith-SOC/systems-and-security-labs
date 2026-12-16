"""Compare an approved role model with a synthetic application snapshot. Read only."""
import json
from datetime import date
from pathlib import Path


def review(model):
    cutoff = date.fromisoformat(model["as_of"])
    roles = model["roles"]
    result, seen = [], set()
    for entry in model["accounts"]:
        account = entry["id"]
        if account in seen or not account:
            raise ValueError("Each identity must have one unique account ID")
        seen.add(account)
        if entry["status"] not in {"active", "inactive"}:
            raise ValueError("Unknown employment status")
        if entry["role"] not in roles:
            raise ValueError("Unmapped role")
        approved = roles[entry["role"]]
        actual = entry["assigned"]
        if not all(isinstance(v, list) and all(isinstance(x, str) and x for x in v)
                   and len(set(v)) == len(v) for v in (approved, actual)):
            raise ValueError("Permissions must be unique nonempty names")
        active = entry["status"] == "active"
        expected = set(approved) if active else set()
        current = set(actual)
        exceptions = {}
        for ex in entry.get("exceptions", []):
            permission = ex["permission"]
            if not ex["approval"].strip() or not permission or permission in exceptions:
                raise ValueError("Invalid exception record")
            exceptions[permission] = date.fromisoformat(ex["through"])
        for permission in sorted(current | expected):
            if not active:
                disposition = "inactive access"
            elif permission not in current:
                disposition = "missing"
            elif permission in expected:
                continue
            elif permission not in exceptions:
                disposition = "excess"
            elif exceptions[permission] < cutoff:
                disposition = "expired exception"
            else:
                disposition = "approved exception"
            result.append((account, permission, disposition))
    return sorted(result)


def report(model):
    rows = review(model)
    actions = {
        "inactive access": "Escalate to identity operations",
        "missing": "Check request and provisioning history",
        "excess": "Confirm removal with application owner",
        "expired exception": "Seek renewed approval or removal",
        "approved exception": "Retain evidence and revisit at expiry",
    }
    lines = [
        "# Access review on " + model["as_of"], "",
        f"{len(model['accounts'])} synthetic accounts · {len(rows)} review rows · "
        f"{sum(r[2] != 'approved exception' for r in rows)} items to investigate", "",
        "| Account | Permission | Disposition | Next step |", "|---|---|---|---|"
    ]
    for account, permission, status in rows:
        lines.append(f"| {account} | {permission} | {status} | {actions[status]} |")
    return "\n".join(lines)


if __name__ == "__main__":
    fixture = Path(__file__).parent / "data" / "snapshot.json"
    print(report(json.loads(fixture.read_text(encoding="utf-8"))))
