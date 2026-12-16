# A review meeting in five decisions

These examples separate initial triage from later closure. The queue compares known exploitation, exposure, potential impact, base severity and finally finding ID. This is one transparent lab policy. A confirmed incident, a binding deadline, a critical dependency or evidence that a finding is inapplicable could change the order.

| Intake order | Decision and owner | What could change the decision |
| --- | --- | --- |
| Production web server | Web operations gets the first call because the affected service is exposed and exploitation is known. | Verify whether the affected feature is active and reachable. Suspected compromise prompts incident response in parallel. |
| Domain controller | Identity services starts coordination alongside web operations. Loss of trust in authentication could affect many services. | Confirmed local activity or evidence of identity compromise would take immediate priority. Preserve service continuity and test authentication after approved work. |
| Employee workstation | Desktop support validates the finding and any indication of local activity. | A privileged user or many affected endpoints raise impact. Missing follow-up coverage prevents closure. |
| Internal file server | Storage plans the high-severity change and checks backup readiness. | Broad exposure or sensitive shared data could put this ahead of the workstation. |
| Development server | Engineering confirms isolation, business use and the next maintenance window. | A shared identity, production data or release dependency could invalidate the isolation assumption. |

An absence of reported exploitation means unknown. It is never proof of safety. Even a known exploited weakness alone does not prove a local incident.

## When a maintenance window is denied

1. Confirm the outage concern and summarize the affected service, evidence, likely consequence and applicable deadline.
2. Offer a tested alternative window or staged maintenance. Ask engineering to evaluate an appropriate interim control and confirm it works.
3. Escalate through the emergency change and security risk process. Record who has authority to approve an exception and when it will expire. An analyst cannot silently accept risk on someone else's behalf.
4. Keep an owner and review time on the open item. If there are signs of compromise, invoke the incident response process immediately.
5. After the authorized change, verify fresh evidence, relevant coverage, finding resolution and normal service. Reopen if any check fails.

## Reading the fixture

The CSV contains invented observations. `known_exploitation=no` means no known reports in this exercise. `impact` is a scenario assumption. For a change marked `applied`, `fresh_check` means the follow-up was after the change on the same asset, `covered` means the relevant authenticated checks actually completed, `cleared` means the issue is absent from that assessment and `healthy` means a defined service test passed. When a check was not run the example uses `no`, which is insufficient to close.

The script has no direct access to a scanner. It trusts the entered observations and evaluates their completeness. An evidence reviewer still needs to validate their source and timing.
