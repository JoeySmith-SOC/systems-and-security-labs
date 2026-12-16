# Remediation review

Synthetic exercise. Intake order is frozen before changes.

**5 findings · 1 verified · 4 open**

| Finding | System | Base | Exposure | Exploited in the wild | Impact | Owner | Decision |
|---|---|---:|---|---|---|---|---|
| LAB-12 | Production web server | 9.8 | public | Yes | critical | Web operations | Mitigated |
| LAB-15 | Domain controller | 8.1 | internal | Yes | critical | Identity services | Verified |
| LAB-14 | Employee workstation | 7.5 | internal | Yes | moderate | Desktop support | Hold |
| LAB-11 | Internal file server | 10.0 | internal | Unknown | high | Storage | Planned |
| LAB-13 | Development server | 9.8 | isolated | Unknown | moderate | Engineering | Triage |

## Next actions

- **LAB-12 · Web operations** — Keep the exception open. Confirm the fallback control and set a review time.
- **LAB-15 · Identity services** — Retain evidence and close the ticket.
- **LAB-14 · Desktop support** — Restore coverage and repeat the assessment.
- **LAB-11 · Storage** — Confirm the approved window, backup and service test with the owner.
- **LAB-13 · Engineering** — Check applicability and confirm the system boundary with its owner.

Known exploitation refers to outside reporting. It does not establish a local incident.
The example assumes comparable deadlines and no local incident indicators.
