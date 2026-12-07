# The $135K Question

### Who was behind the headline salary?

**3,755 salary records** &nbsp;·&nbsp; **2020–2023** &nbsp;·&nbsp; **Built with Power BI + Python**

[**Download the Power BI dashboard ↗**](AI_Data_Science_Salary_Dashboard.pbix) &nbsp;·&nbsp; [View the dataset](ds_salaries.csv)

![Power BI salary analysis showing role rankings, pay distributions, and experience filters](Salary_Analysis.png)

> [!IMPORTANT]
> **67% of the salary records were senior-level.** That was the finding that changed how I read the $135,000 median. The mix of experience levels matters as much as the number itself.

---

## The experience gap

| Entry-level average | Overall median | Executive-level average |
| :---: | :---: | :---: |
| **$78.5K** | **$135K** | **$194.9K** |

Executive-level records averaged roughly **2.5×** the entry-level figure. The salary analysis page lets you filter by experience and see how role and company size change the comparison.

[![Power BI overview showing reported salary by experience and company size](overview.png)](overview.png)

## Where work happened

**1,923 on-site** &nbsp; / &nbsp; **1,643 fully remote** &nbsp; / &nbsp; **189 hybrid**

The global view shows how salary submissions were distributed across locations, years, and work arrangements.

[![Power BI global trends showing work arrangements, yearly submission counts, and a map](Global_Trends.png)](Global_Trends.png)

---

## Behind the dashboard

I used **Python** to check for missing values, duplicates, and category coverage. I used **Power BI** to compare USD-standardized compensation and build three interactive report pages. The supporting Python script applies a minimum record count when ranking roles.

> [!NOTE]
> These are anonymous, self-reported salary submissions. Chart labels such as “Total jobs,” “Most In-Demand,” and “Job Growth” refer to counts within this sample.

<details>
<summary><strong>Reproduce the data checks</strong></summary>

```bash
pip install -r requirements.txt
python analysis/validate_and_summarize.py
```

[Data dictionary](DATA_DICTIONARY.md) · [Original data source](https://github.com/foorilla/ai-jobs-net-salaries)

</details>

**Skills demonstrated** · Data validation · KPI reporting · Technical documentation  
**Operations applications** · Rack inventories · Connectivity test records · Shift handoff reporting
