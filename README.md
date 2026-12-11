# 📊 Meghalaya AI Teacher Training Programme — End-to-End MIS & Power BI Analytics

An end-to-end **Management Information System (MIS)** and **Business Intelligence (BI)** reporting solution designed to track, analyze, and monitor a large-scale AI Teacher Training Programme across **7 districts in Meghalaya** (excluding Garo Hills).

The project covers the complete data lifecycle: **synthetic relational data generation (Python) → automated tracking & pivot analysis (Advanced Excel) → interactive executive storytelling (Power BI) → actionable management reporting**.

---

## 🎯 Project Scope & Contractual Targets

| Metric | Target | Achieved | Achievement % |
| :--- | :---: | :---: | :---: |
| **Districts Covered** | 7 | 7 | **100.0%** |
| **Schools Covered** | 1,300 | 1,248 | **96.0%** |
| **Teachers Trained** | 8,500 | 4,284 | **50.4%** |
| **Student Outreach** | 3,80,000 | 2,25,651 | **59.4%** |

---

## 🛠️ Tools & Technologies Used

* **Python (`pandas`, `random`, `os`):** Generated realistic, relational synthetic datasets across 6 normalized tables with consistent IDs and district mappings.
* **Advanced Excel:** Built automated MIS trackers using `XLOOKUP`, `IFERROR`, `COUNTIFS`, `SUMIFS`, nested `IF` logic, RAG Conditional Formatting, and 6 interactive Pivot Tables with Slicers.
* **Power Query:** Cleaned, transformed, and structured raw CSV files into normalized Excel Tables.
* **Power BI Desktop:** Designed a Star/Snowflake Data Model, created a dedicated `_Measures` table with custom DAX formulas, and built a 2-page interactive dashboard.

---

## 🗂️ Relational Database Architecture (6 Tables)

Instead of storing all records in a single flat sheet, the system is normalized into **6 connected tables** to eliminate data redundancy and optimize Power BI performance:

1. **`District_Targets` (7 Rows):** District-level contractual targets vs. live formula-driven achievements.
2. **`School_Master` (1,300 Rows):** Master registry of schools with unique `School_Code`, block details, and coverage status.
3. **`Batch_Master` (28 Rows):** Training cohort schedules, modes, enrollment counts, and completion rates.
4. **`Teacher_MIS_Tracker` (8,500 Rows):** Core transactional tracker capturing mobilization status, attendance %, completion status, and pre/post-training scores.
5. **`Attendance_Log` (42,500 Rows):** Daily session-level attendance records (8,500 teachers × 5 training days).
6. **`Student_Outreach` (1,300 Rows):** School-level student cascade reach driven by active trained teachers.

---

## 📈 Power BI Dashboard Preview

### Page 1: Executive Overview (Macro View)
*Tracks high-level KPIs against contractual targets, district scorecards, and the teacher mobilization funnel.*

![Executive Overview Dashboard](https://github.com/MalayBhunia/Meghalaya-ai-teacher-training-mis-dashboard/blob/main/Anudip_AI_Teacher_Training_MIS/Executive_Overview.png)

---

### Page 2: Training Operations & Deep-Dive (Micro View)
*Analyzes batch-wise completion, pre-vs-post assessment score gains, and highlights operational bottlenecks (dropouts, refresher needs, and unreached schools).*

![Training Operations Dashboard](https://github.com/MalayBhunia/Meghalaya-ai-teacher-training-mis-dashboard/blob/main/Anudip_AI_Teacher_Training_MIS/Teacher_Training.png)

---

## 💡 Key Analytical Findings & Recommendations

* **Strong Breadth, Low Depth:** While **96.0% of schools (1,248)** have been reached, overall teacher achievement stands at **50.4% (4,284)**—averaging **3.4 trained teachers per school** against the target of **6.5**.
* **Proven Learning Impact:** Among completed teachers, average assessment scores jumped from **45.2 (Pre-Training)** to **65.3 (Post-Training)**—a **+20.1 point** improvement with a **64.7% pass rate**.
* **Operational Bottlenecks:**
  * **3,420 teachers** remain in *Pending (1,796)* or *Declined (1,624)* status.
  * **796 enrolled teachers (15.7%)** dropped out (averaging 56.8% attendance against the 80% requirement).
  * **1,511 completed teachers (35.3%)** scored below 60 and require refresher support.
  * **52 schools** still have zero trained teachers.
* **Actionable Strategy:** Run cluster batches inside already-covered schools to convert pending teachers, introduce weekend catch-up sessions to curb dropouts, and deploy short digital refresher modules for low-scoring teachers.

---

## 📁 Repository Structure

```text
├── Python_Scripts/                  # Scripts for generating relational dummy datasets
├── 1_Meghalaya_AI_Teacher_MIS.xlsx  # Automated Excel tracker & 6 Pivot Tables
├── 2_Meghalaya_AI_Dashboard.pbix    # Interactive 2-page Power BI report
├── 3_Dashboard_Preview.pdf          # PDF export of the Power BI dashboard
├── 4_Management_Summary.pdf         # 1-page executive summary report
└── README.md                        # Project documentation
```

---

## 👤 Author

**Malay Bhunia**  
*MIS Executive & Data Analytics Enthusiast*  
*Skills: Advanced Excel | Power BI | SQL | Python | Data Visualization*
