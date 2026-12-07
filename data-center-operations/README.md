# Data Center Field Operations Dashboard

**Power BI case study · Rack deployment, connectivity validation, and break/fix**

This project models a data center field team's handoff from rack installation to deployment readiness. The report shows which racks are ready, which fiber and copper links still need validation, and which tickets the incoming shift needs to pick up.

![Field operations overview showing rack readiness, validated links, unresolved tickets, and deployment status](overview.svg)

*Static preview calculated from the same synthetic records as the Power BI report.*

## Report pages

| Page | What you can investigate |
| --- | --- |
| Deployment Readiness | Filter by scheduled week, data hall, or shift. Review rack-and-stack and cabling milestones, readiness by rack, and recorded handoff dates. |
| Connectivity Validation | Filter by data hall, fiber or copper, and link role. Check pass, fail, and pending results for uplinks, storage, and management connections. |
| Break/Fix Queue | Filter by ticket status, data hall, or issue. Review priorities, troubleshooting actions, next steps, and time to resolve. |

## What the sample shows

- **108 of 120 racks were ready for handoff (90.0%).** Eight were in progress and four were blocked.
- **662 of 720 planned links had been validated.** Of the validated links, 658 passed and four failed. The remaining 58 were pending.
- **Seven of 26 tickets were unresolved.** The 19 resolved tickets had a median resolution time of 21 hours.
- **Every blocked rack has a failed link and an unresolved ticket.** For example, RACK-085 has a failed copper management link. Ticket details show the recorded check and the next action.

## Open the report

1. Download or clone the repository and keep the Power BI project folders together.
2. Open [DataCenterFieldOperations.pbip](DataCenterFieldOperations.pbip) in a current version of Power BI Desktop for Windows with project and enhanced report format support.
3. Use **Home → Refresh** to populate the report. Its sample data is embedded in the model and uses no external file paths or credentials.

The embedded sample matches the downloadable [rack deployment records](data/rack-deployments.csv), [connectivity checks](data/connectivity-checks.csv), and [break/fix tickets](data/break-fix-tickets.csv). Run the following from the repository root to verify the relationships and reproduce the headline metrics.

```bash
python data-center-operations/validate_data.py
```

## Metric definitions

| Metric | Definition |
| --- | --- |
| Handoff readiness | Racks with rack-and-stack and cabling complete and all planned links passing, divided by all racks in scope. Weekly results group racks by scheduled week at the sample snapshot. |
| Links validated | Planned links with a recorded Pass or Fail result at the sample snapshot. |
| Link pass rate | Passed links divided by validated links. Pending links are excluded from this rate. |
| Unresolved tickets | Tickets with an Open or In progress status. |
| Median resolution hours | Median elapsed hours from opening to closure for resolved tickets. |

The model contains 120 fictional racks across two fictional data halls and 12 scheduled weeks. It uses one row per rack, one row per planned link, and one row per ticket. Rack ID relates the deployment records to the validation and ticket records, so a data hall filter narrows both. All records are synthetic portfolio examples.
