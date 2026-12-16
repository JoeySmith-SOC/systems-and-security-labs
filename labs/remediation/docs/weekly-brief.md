# Remediation review brief

**Five fictional findings · One verified closure · Four open items**

The web service has temporary protection. The highest base score belongs to the file server, but the web service gets the first coordination call given its exposure and known exploitation elsewhere. No evidence in this exercise establishes a local incident.

| Ticket | Owner | Decision for this review | Evidence needed at the next review |
|---|---|---|---|
| LAB-12 | Web operations | Retain the mitigation and request a decision on timing | Proof the interim control still works, a risk owner, expiry and the permanent change window |
| LAB-15 | Identity services | Close with evidence | Retain the post-change assessment and successful sign-in check |
| LAB-14 | Desktop support | Hold closure | Repeat the check with coverage of the affected component and confirm workstation health |
| LAB-11 | Storage | Plan a change | Confirm dependencies, recovery readiness and a file access test with the owner |
| LAB-13 | Engineering | Check applicability | Confirm isolation and whether the relevant feature is in use |

## Decision to escalate

If the web service cannot enter the next approved window, request an exception decision from the accountable risk owner and set a review date. A missed deadline or evidence of compromise changes the escalation path.

## How to verify the brief

Run `python3 lab.py triage` from the remediation folder. Compare [the queue](../examples/queue.md) with [the decision rules](decisions.md). This snapshot has no due dates or prior reporting period. It cannot support a claim about overdue work, time to resolution or trends.
