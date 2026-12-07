# Data Center Hardware Quality Dashboard

Power BI case study · 120 simulated rack inspections · 12 weeks

This dashboard models rack acceptance before equipment is released for deployment. It helps a quality engineer identify where first-pass failures concentrate and see which Quick Response Quality Control (QRQC) cases still require follow-up.

![Static preview with rack count, first-pass yield, failure count, open cases, weekly yield and failures by stage](overview.svg)

*Static preview calculated from the same sample data as the Power BI report.*

## What the report shows

| Page | Use it to |
| --- | --- |
| Rack Acceptance Overview | Filter by week, shift or build line. Track volume, first-pass yield and the failure stages that contributed the most cases. |
| QRQC Follow-up | Filter by status, build line or failure stage. Review defects, the recorded root cause, containment or corrective action, and the time it took to close cases. |

## Sample findings

- **94 of 120 racks passed on the first attempt (78.3%).** Weekly yield increased from 70% in the first six weeks combined to 86.7% in the final six weeks combined.
- **Fiber link checks accounted for 14 of 26 first-pass failures (53.8%).** The example points to fiber connector cleanliness as the first investigation priority.
- **23 of 26 cases were closed.** Closed cases averaged **3.7 calendar days** to close. The remaining three cases were open at the report snapshot.

## Open the Power BI report

1. Clone or download the repository and keep the project folders together.
2. Open [RackAcceptanceQuality.pbip](RackAcceptanceQuality.pbip) in a current version of Power BI Desktop for Windows with Power BI Project and enhanced report format support.
3. Select **Home → Refresh** to load the sample tables and use the two report tabs. The sample data is embedded in the Power Query partitions and refreshes without a local CSV path or external credentials.

The [inspection CSV](data/inspections.csv) and [QRQC CSV](data/qrqc-cases.csv) mirror the embedded sample tables. To reproduce the headline figures and check that the CSVs match the model:

```bash
python data-center-quality/validate_data.py
```

## Metric definitions

| Metric | Definition |
| --- | --- |
| Racks tested | Count of unique rack acceptance records. Each record represents the rack's first attempt. |
| First-pass yield | Racks passing on the first attempt divided by all racks tested in the selected scope. |
| First-pass failures | Racks failing their first attempt. The dataset records one primary defect and one QRQC case per failed rack. |
| Open cases | QRQC cases with status Open at the sample snapshot. A week filter on the overview refers to the inspection week. |
| Average days to close | Mean calendar days between opening and closing, calculated only for closed cases. |

The inspections table filters the QRQC table through Rack ID. The first-pass yield denominator comes from the inspections table, which includes all first attempts. All racks, test results and cases are simulated. The yield trend is a property of the sample and cannot establish the effect of a corrective action.

The [original salary dashboard](../) shows the same data validation and reporting workflow applied to a compensation dataset.
