# AI & Data Science Compensation Dashboard

**Power BI portfolio project | 3,755 salary records | 2020–2023**

I built a three-page Power BI dashboard to turn public AI, machine learning, and data science salary records into a report people can explore by role, experience, company size, geography, and work arrangement. I defined the KPIs, standardized salary comparisons in USD, and used Python to check the underlying records and reproduce the headline figures.

![Dashboard overview](overview.png)

## Relevance to Data Center and Network Operations

This project demonstrates a reporting workflow I can apply to data center and network operations. I checked source records before summarizing them, defined what each KPI counted, and built views that let a reviewer move from a high-level metric to the records behind it.

- **Validate records before reporting.** I checked for missing values, duplicates, and category coverage. The same checks can help keep rack inventories, port maps, and cable records accurate.
- **Define KPIs and break them down by category.** I compared results across roles, experience levels, and years. In field operations, that same approach can help track deployment readiness by site, connectivity checks by link type, or ticket backlog by shift.
- **Document findings for handoff.** I recorded metric definitions and dataset limitations so another person could review the results and understand how they were calculated. That practice carries over to shift handoffs and ticket updates.

## Dashboard Pages

### 1. Job Market Overview

Summarizes the 3,755 salary records and compares reported compensation by experience level and company size. The average reported salary was approximately **$137,570**, and the median was **$135,000**.

### 2. Salary Analysis

Compares reported pay across roles, experience levels, and company sizes. Executive-level records averaged approximately **$194,900**, compared with **$78,500** for entry-level records. The supporting Python script applies a minimum record count when ranking roles by average salary.

![Salary Analysis](Salary_Analysis.png)

### 3. Global Trends

Shows where salary records are concentrated and how the sample is distributed by year and work arrangement. It includes **1,923 on-site**, **1,643 fully remote**, and **189 hybrid** observations.

![Global Trends](Global_Trends.png)

## Data and Validation

The dashboard uses anonymous, self-reported salary records from the [Global AI/ML/Data Science Salary Index](https://github.com/foorilla/ai-jobs-net-salaries). Chart labels such as “Total jobs,” “Most In-Demand,” and “Job Growth” refer to counts of salary submissions in this sample. Senior-level records account for **67%** of the sample, which affects how the overall averages should be interpreted.

See the [data dictionary](DATA_DICTIONARY.md) for field definitions. To reproduce the data checks and summary figures:

```bash
pip install -r requirements.txt
python analysis/validate_and_summarize.py
```

**Skills demonstrated:** Power BI · Python · Data validation · KPI reporting · Technical documentation
