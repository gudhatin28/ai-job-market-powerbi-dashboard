![Inside AI Compensation — an interactive Power BI case study](https://capsule-render.vercel.app/api?type=waving&color=0%3A172554%2C50%3A6D28D9%2C100%3A0891B2&height=210&section=header&text=Inside%20AI%20Compensation&fontSize=48&fontColor=FFFFFF&fontAlignY=36&desc=An%20interactive%20Power%20BI%20case%20study&descSize=17&descAlignY=58)

<p align="center">
  <img alt="3,755 salary records" src="https://img.shields.io/badge/3%2C755-Salary%20records-0E7490?style=for-the-badge&amp;labelColor=201A32">
  <img alt="$135K median salary" src="https://img.shields.io/badge/%24135K-Median%20salary-7C3AED?style=for-the-badge&amp;labelColor=201A32">
  <img alt="67% senior-level records" src="https://img.shields.io/badge/67%25-Senior%20level-BE185D?style=for-the-badge&amp;labelColor=201A32">
</p>

<h2 align="center">The median salary was $135K. Who was behind that number?</h2>

I built this three-page Power BI dashboard to explore **3,755 AI and data science salary records from 2020–2023**. Senior-level professionals accounted for two-thirds of the sample, a detail that changes how you read the headline figure.

[![Download the Power BI report](https://img.shields.io/badge/Power%20BI-Open%20report-F2C811?style=for-the-badge&logo=powerbi&logoColor=F2C811&labelColor=201A32)](AI_Data_Science_Salary_Dashboard.pbix)  
[Browse the dataset](ds_salaries.csv) · [Read the data dictionary](DATA_DICTIONARY.md)

---

## 🔵 Market Overview

**Start here.** See how reported compensation varies by experience and company size, and check how many salary records are behind the headline figures.

![Market overview showing salary KPIs and compensation by experience and company size](overview.png)

## 🟣 Salary Deep Dive

**$78.5K vs. $194.9K.** That’s how average reported salaries compared for entry-level and executive-level records in this sample. Use the experience slicer to explore role comparisons and salary distributions.

![Salary analysis showing role rankings, salary distributions, and experience filters](Salary_Analysis.png)

## 🟠 Global Trends

**Where and how did people work?** The sample included **1,923 on-site**, **1,643 fully remote**, and **189 hybrid** salary submissions. The charts show how the records were distributed across locations and years.

![Global trends showing work arrangements, annual salary submission counts, and a map](Global_Trends.png)

---

### 🛠️ Behind the dashboard

I used **Python and pandas** to check for missing and duplicate records, **USD-standardized salaries** to compare compensation across currencies, and **Power BI** to make the results interactive. The Python role rankings use a minimum record threshold to limit the influence of very small groups.

The dataset contains anonymous, self-reported salaries. Labels such as “Total jobs,” “Most In-Demand,” and “Job Growth” in the screenshots describe salary submissions in the sample.

<details>
<summary><strong>Run the validation checks</strong></summary>

```bash
pip install -r requirements.txt
python analysis/validate_and_summarize.py
```

</details>

**Portfolio takeaway** · The same workflow of validating records, monitoring KPIs, and documenting findings applies to rack inventories, connectivity test logs, and ticket queues.

**Data source** · [Global AI/ML/Data Science Salary Index](https://github.com/foorilla/ai-jobs-net-salaries)
