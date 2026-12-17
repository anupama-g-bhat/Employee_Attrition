# Employee Attrition Analytics Dashboard

An interactive data analytics dashboard built with **Python** and **Streamlit** that analyses the IBM HR Analytics Employee Attrition & Performance dataset to uncover the key drivers of employee turnover.

---

## 📁 Project Structure
```
├── app.py                                        # Main Streamlit dashboard (single file)
├── WA_Fn-UseC_-HR-Employee-Attrition.csv        # IBM HR dataset (1,470 rows × 35 columns)
├── requirements.txt                              # Python dependencies
├── Employee_Attrition_Report.docx               # Full project report
├── powerbi/                                      # Power BI dashboard
│   ├── 01_overview.png                           # Screenshot: KPI overview
│   ├── 02_Who_is_leaving.png                     # Screenshot: attrition by department and role
│   ├── 03_drivers.png                            # Screenshot: factors linked to attrition
│   ├── 04_insights_&_recommendation...png        # Screenshot: insights and recommendations
│   └── Attrition_Analysis.pdf                    # Static PDF export of the report
└── README.md                                     # This file
```
---

## 📊 Dataset

| Attribute | Details |
|---|---|
| **Source** | [IBM HR Analytics — Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) |
| **File** | `WA_Fn-UseC_-HR-Employee-Attrition.csv` |
| **Records** | 1,470 employees |
| **Features** | 35 columns |
| **Target** | `Attrition` (Yes / No) |
| **Missing Values** | None (fully synthetic dataset) |

---

## 🚀 Getting Started

### 1. Clone or download the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`.

> **Note:** The CSV file must be in the same directory as `app.py`.

---

## 🛠️ Tech Stack

| Library | Version | Purpose |
|---|---|---|
| Python | 3.x | Core language |
| Streamlit | >=1.57.0 | Interactive dashboard framework |
| Pandas | >=2.3.0 | Data loading, cleaning, aggregation |
| Plotly | >=7.0.0 | Interactive charts |
| NumPy | >=1.26.4 | Numerical operations |

---

## 📋 Dashboard Sections

### 1. Overview KPIs
Three summary metrics displayed as `st.metric` tiles:
- **Total Employees:** 1,470
- **Overall Attrition Rate:** 16.1%
- **Average Tenure:** 7.0 years

### 2. Attrition Rate by Department & Job Role
Side-by-side bar charts showing attrition rates per department and job role.

| Department | Attrition Rate |
|---|---|
| Sales | 20.6% |
| Human Resources | 19.0% |
| Research & Development | 13.8% |

Top attrition roles: Sales Representative (39.8%), Laboratory Technician (23.9%), Human Resources (23.1%).

### 3. OverTime vs Attrition
Bar chart comparing attrition rates by overtime status:
- **OverTime = Yes:** 30.5%
- **OverTime = No:** 10.4%

### 4. Job Satisfaction vs Attrition
Bar chart showing attrition rate per satisfaction level (1–4):
- Level 1 – Low: 22.8%
- Level 2 – Medium: 16.4%
- Level 3 – High: 16.5%
- Level 4 – Very High: 11.3%

### 5. Median Monthly Income by Job Level
Grouped bar chart comparing median income for employees who left vs stayed, broken down by Job Level (1–5).

### 6. Average Tenure: Left vs Stayed
Bar chart comparing average years at company:
- **Stayed:** 7.4 years
- **Left:** 5.1 years

---

## ⚙️ Data Preprocessing

The following steps are applied in `load_data()` (cached with `@st.cache_data`):

1. CSV loaded with `encoding='utf-8-sig'` to strip the UTF-8 BOM on the first column.
2. Constant/ID columns dropped: `EmployeeCount`, `StandardHours`, `Over18`, `EmployeeNumber`.
3. Null check: if nulls exist, `st.warning()` is shown and affected rows are dropped (no crash).
4. Numeric attrition flag created: `AttritionFlag = 1` (left) / `0` (stayed).
5. Readable labels mapped for `JobSatisfaction`: 1 = Low, 2 = Medium, 3 = High, 4 = Very High.

---

## 🔍 Key Findings

1. Overall attrition rate is **16.1%** — approximately 1 in 6 employees left.
2. **Sales** is the highest-attrition department (20.6%); **R&D** the lowest (13.8%).
3. **Sales Representatives** face the highest role-level attrition at **39.8%**.
4. Employees working **overtime** are ~3× more likely to leave (30.5% vs 10.4%).
5. Lower job satisfaction strongly correlates with higher attrition (22.8% at Level 1 vs 11.3% at Level 4).
6. Employees who left had a shorter average tenure (**5.1 years**) than those who stayed (**7.4 years**).

---

## 📄 Project Report

A full professional report is available at [`Employee_Attrition_Report.docx`](Employee_Attrition_Report.docx), covering:
- Abstract / Executive Summary
- Introduction & Problem Statement
- Objectives
- Dataset Description
- Methodology & Tools
- Dashboard Features & Analysis (with exact values)
- Key Findings, Conclusion, Future Scope, and References

---
## 📊 Power BI Dashboard

The same IBM HR dataset, analysed in Power BI Desktop as a no-code alternative to the Streamlit app.

### Pages
| Page | What it shows |
|------|---------------|
| Overview | KPI cards: total employees, attrition rate, average tenure |
| Who is leaving | Attrition by department and job role |
| Drivers | Overtime, job satisfaction and other factors linked to attrition |
| Insights & recommendations | Key findings and suggested actions |

### Preview
![Overview](powerbi/01_overview.png)
![Who is leaving](powerbi/02_Who_is_leaving.png)
![Drivers](powerbi/03_drivers.png)

### Report
- **Static report:** [Attrition_Analysis.pdf](powerbi/Attrition_Analysis.pdf)

  
## 📦 Requirements

```
streamlit>=1.57.0
pandas>=2.3.0
plotly>=7.0.0
numpy>=1.26.4
```

Install with:
```bash
pip install -r requirements.txt
```
