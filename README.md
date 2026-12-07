![Inside AI and Data Science Pay. The median reported salary was $135K across 3,755 records, 67% of them senior-level. Average pay was $78.5K for entry-level and $194.9K for executive-level records.](assets/ai-compensation-cover.png)

# Inside AI & Data Science Pay

[**Download the Power BI report ↗**](AI_Data_Science_Salary_Dashboard.pbix) · [Explore the data](ds_salaries.csv) · [Run the validation](#behind-the-numbers)

The median reported salary was **$135,000**. Then I checked who was represented. **Two out of every three records were senior-level.** That changed how I read the headline number and became the question behind this dashboard.

## Start with the overview

[![Power BI overview showing salary KPIs and compensation by experience and company size](overview.png)](overview.png)

| What the dashboard tracks | What surfaced in the sample |
| --- | --- |
| **$137.6K average reported salary** | The report standardizes compensation in USD. |
| **2,516 senior-level records** | Senior-level submissions make up 67% of the sample. |
| **1,923 on-site records** | The sample also includes 1,643 fully remote and 189 hybrid submissions. |

## Explore the other two views

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="Salary_Analysis.png"><img src="Salary_Analysis.png" alt="Salary Analysis page with role comparisons, pay distributions, and experience filters" width="100%"></a>
      <br><strong>Salary Deep Dive</strong>
      <br>See how pay varies by role, experience level, and company size.
      <br><a href="Salary_Analysis.png">Open full-size view ↗</a>
    </td>
    <td width="50%" valign="top">
      <a href="Global_Trends.png"><img src="Global_Trends.png" alt="Global Trends page with work-arrangement breakdown, annual counts, and a map" width="100%"></a>
      <br><strong>Global Trends</strong>
      <br>Explore where submissions came from and how work arrangements were reported.
      <br><a href="Global_Trends.png">Open full-size view ↗</a>
    </td>
  </tr>
</table>

## Behind the numbers

I used **Python** to check required fields, missing values, and duplicates. In **Power BI**, I compared salaries in USD and built three views to explore the records. The Python role rankings use a minimum sample-size threshold so a title with only a few submissions doesn’t lead the comparison.

> [!NOTE]
> The dataset contains anonymous, self-reported salary records from 2020–2023. Labels in the original charts such as “Total jobs,” “Most In-Demand,” and “Job Growth” reflect submission counts in the sample.

<details>
<summary><strong>Run the validation and summary script</strong></summary>

```bash
pip install -r requirements.txt
python analysis/validate_and_summarize.py
```

</details>

**Portfolio skills** · Data validation · KPI reporting · Technical documentation  
**Operations applications** · Rack inventory reconciliation · Connectivity test reporting · Shift handoff summaries

[Data dictionary](DATA_DICTIONARY.md) · [Original dataset](https://github.com/foorilla/ai-jobs-net-salaries)
