# Department-wise Sales & Customer Analytics Dashboard
### Requirements and Technical Design Document

---

## 1. Project Overview

A Python + Streamlit web app that analyzes one year of sales/transaction data and shows:

1. **Department-wise customer ranking** — highest-sale to lowest-sale customers.
2. **Top purchased category** per department (and overall).
3. **Debit and Credit amount of all products** for the selected year.
4. **Month-wise calculation** of all the above (drill down into any single month).

Designed to be pushed to GitHub as a standalone repo: clean module structure, `.gitignore`, `README.md`, `requirements.txt`, and sample data included so anyone who clones it can run it immediately.

---

## 2. Goals & Objectives

- Rank customers by sales value within each department to spot top/bottom performers.
- Identify which product category is purchased the most (overall and per department).
- Track Debit vs Credit amounts per product to see net financial movement.
- Support both a **whole-year view** and a **month-by-month view** without duplicating logic.
- Ship as a GitHub-ready repository.

---

## 3. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR-1 | The system shall load transaction data with at least: Date, Department, Customer, Product, Category, Type (Debit/Credit), Amount. |
| FR-2 | The system shall provide a **Year selector**. |
| FR-3 | The system shall provide a **Department selector** (including an "All Departments" option). |
| FR-4 | The system shall display **customers ranked from highest sale to lowest sale** for the selected department and year (bar chart + table). |
| FR-5 | The system shall display the **top purchased category** (by amount) for the selected department and year, plus a ranked list of all categories. |
| FR-6 | The system shall display **Debit and Credit totals for every product** for the selected year (table + chart), including Net (Credit − Debit). |
| FR-7 | The system shall provide a **Month selector** ("All Months" = yearly view, or a specific month) that re-runs FR-4, FR-5, FR-6 scoped to that month. |
| FR-8 | The system shall display KPI cards: Total Credit, Total Debit, Net Amount for the current filter selection. |
| FR-9 | The system shall allow exporting any displayed table as CSV. |
| FR-10 | The system shall handle a department/month with no transactions gracefully (no crash, clear "no data" message). |
| FR-11 | The system shall allow filtering the customer ranking and category ranking to "Top N" (e.g., Top 10) for readability when there are many customers/categories. |

## 4. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-1 | Should comfortably handle 50,000–100,000 transaction rows with sub-3-second interaction. |
| NFR-2 | Code split into `data_loader.py`, `aggregations.py`, `charts.py`, `app.py` — no business logic inside UI callbacks. |
| NFR-3 | Data source path configurable; CSV by default, easy to point at a DB later. |
| NFR-4 | Uses `st.cache_data` for load + aggregation where useful. |
| NFR-5 | Repo structured for GitHub: `.gitignore`, `README.md`, `LICENSE` (optional), `requirements.txt`. |

---

## 5. Data Model

Single **transactions table** — one row per line-item transaction:

| Column        | Type    | Description |
|---------------|---------|--------------|
| `date`        | Date    | Transaction date (YYYY-MM-DD) |
| `department`  | String  | e.g., Electronics, Grocery, Apparel, Furniture |
| `customer`    | String  | Customer name / ID |
| `product`     | String  | Product name |
| `category`    | String  | Product category (e.g., "Mobiles", "Snacks") |
| `type`        | String  | `Credit` (sale/revenue) or `Debit` (refund/cost/return) |
| `amount`      | Float   | Transaction amount (always positive; sign implied by `type`) |

**Sample row:**
```
date, department, customer, product, category, type, amount
2026-03-12, Electronics, Ravi Kumar, Wireless Mouse, Accessories, Credit, 1499
2026-03-14, Electronics, Ravi Kumar, Wireless Mouse, Accessories, Debit, 200
```
> `Credit` = money coming in (a sale). `Debit` = money going out against that product (return, refund, discount adjustment, or cost). Net = Credit − Debit.

---

## 6. Repository Structure (GitHub-ready)

```
dept-sales-analytics/
├── app.py                     # Streamlit entry point
├── modules/
│   ├── __init__.py
│   ├── data_loader.py         # Load & validate data
│   ├── aggregations.py        # Ranking / grouping logic (year + month aware)
│   └── charts.py              # Plotly chart builders
├── data/
│   └── transactions.csv       # Sample dataset (1 year, replace with your own)
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE                    # optional, MIT suggested
```

---

## 7. Tech Stack

| Layer         | Choice |
|---------------|--------|
| Language      | Python 3.10+ |
| UI            | Streamlit |
| Data handling | pandas |
| Charts        | Plotly |
| Data source   | CSV (default), swappable |
| Version control | Git + GitHub |

`requirements.txt`
```
streamlit>=1.35
pandas>=2.0
plotly>=5.20
openpyxl>=3.1
```

---

## 8. UI / Page Design

**Sidebar filters:**
- Year selector
- Department selector (`All Departments` + individual departments)
- Month selector (`All Months (Yearly)` + Jan–Dec)
- Top N slider (for customer/category rankings, default 10)
- File uploader (optional, to swap in your own CSV/Excel)

**Main area:**
1. **KPI row** — Total Credit, Total Debit, Net (for current filters)
2. **Customers: Highest → Lowest Sale** — horizontal bar chart (sorted) + full table, scoped to selected department + year/month
3. **Top Category Purchased** — bar chart of all categories ranked by amount, with the #1 category called out; donut chart of category share
4. **Debit & Credit by Product** — table + grouped bar chart of every product's Debit, Credit, Net for the selected year/month
5. **Export buttons** under each table (CSV download)

Switching the **Month selector** from "All Months" to a specific month re-computes sections 2–4 for that month only — same layout, no separate page needed.

---

## 9. Interaction Flow

```
User opens app
   ↓
Selects Year + Department (sidebar)
   ↓
Sees yearly: customer ranking, top category, product debit/credit
   ↓
Switches Month filter to e.g. "March"
   ↓
Same three sections re-render scoped to March only
```

---

## 10. Edge Cases & Validation

- Missing required columns on upload → `st.error()` listing expected columns.
- Department/month combination with zero rows → `st.info("No data for this selection")`.
- Customers or categories tied on amount → stable sort by name as tiebreaker.
- Large number of customers → Top-N slider keeps charts readable; full table still available with search/sort via `st.dataframe`.

---

## 11. Future Enhancements

- Customer segmentation (e.g., high-value vs low-value tiers)
- Year-over-year customer retention analysis
- Product-level profitability (needs a cost column)
- Scheduled report emails (weekly/monthly PDF export)
- Auth for multi-department managers to see only their own department

---

## 12. Git / GitHub Setup Steps

```bash
# from inside the project folder
git init
git add .
git commit -m "Initial commit: department-wise sales analytics dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/dept-sales-analytics.git
git push -u origin main
```

A `.gitignore` is included so virtual envs, `__pycache__`, and OS files aren't committed.

---

## 13. How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).
