# AI & Data Science Compensation Dashboard

**Power BI case study · 3,755 salary records · 2020–2023**

The median reported salary was **$135,000**. But **67% of the records came from senior-level professionals**. I built this dashboard to explore what the headline figure leaves out, including how pay varies by experience level, role, company size, and work arrangement.

| Salary records | Median reported salary | Average reported salary | Senior-level records |
| :---: | :---: | :---: | :---: |
| **3,755** | **$135,000** | **$137,570** | **67%** |

[Power BI report](AI_Data_Science_Salary_Dashboard.pbix) · [Dataset](ds_salaries.csv) · [Data dictionary](DATA_DICTIONARY.md)

## Explore the dashboard

### 1. Market overview · Who is in the sample?

Senior-level professionals accounted for **2,516 of the 3,755 records**. The overview compares reported pay by experience level and company size, giving readers context before they use the overall average as a benchmark.

![Power BI overview showing reported salary by experience level and company size](overview.png)

### 2. Salary analysis · How much does experience change the picture?

Executive-level records averaged **$194,900**, compared with **$78,500** for entry-level records. This page lets readers compare roles, filter by experience level, and see how reported pay is distributed.

![Power BI salary analysis showing role comparisons, salary distribution, and an experience-level filter](Salary_Analysis.png)

### 3. Global trends · Where did the submissions come from?

The sample included **1,923 on-site**, **1,643 fully remote**, and **189 hybrid** records. This page shows how submissions were distributed by work arrangement, location, and year.

![Power BI global trends showing work arrangements, annual record counts, and geographic distribution](Global_Trends.png)

## How I built and checked it

- **Validated the source data in Python.** I checked required fields, missing values, duplicate rows, and category coverage.
- **Made comparisons consistent.** I used standardized USD salaries and applied a minimum record count in the Python role rankings so that a handful of submissions would carry less weight.
- **Documented what each metric counts.** The data is self-reported. Labels such as “Total jobs,” “Most In-Demand,” and “Job Growth” in the screenshots refer to the number or distribution of salary submissions in this dataset.

## Reproduce the checks

```bash
pip install -r requirements.txt
python analysis/validate_and_summarize.py
```

**Source** [Global AI/ML/Data Science Salary Index](https://github.com/foorilla/ai-jobs-net-salaries)

**Skills demonstrated** Power BI · Python · Data validation · KPI reporting · Technical documentation

The same reporting workflow applies to operational records such as rack inventories, connectivity checks, and ticket queues.
