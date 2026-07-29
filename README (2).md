# 🏬 Department-wise Sales & Customer Analytics Dashboard

A Streamlit dashboard that analyzes a year of transaction data and shows:

- 👥 **Customers ranked highest sale → lowest sale**, per department
- 🏷️ **Top purchased category**, per department (with full ranking)
- 💳 **Debit & Credit amount for every product**
- 📅 **Month-wise breakdown** of all the above — pick "All Months" for the yearly view or any single month to drill in

## Demo Data

A ready-to-use sample dataset (`data/transactions.csv`) with one year (2025) of transactions across 4 departments, 25 customers, and dozens of products is included — clone and run, no setup needed.

## Screenshots

_Add screenshots here after running the app locally._

## Tech Stack

- Python 3.10+
- [Streamlit](https://streamlit.io/) — UI
- [pandas](https://pandas.pydata.org/) — data processing
- [Plotly](https://plotly.com/python/) — interactive charts

## Project Structure

```
dept-sales-analytics/
├── app.py                     # Streamlit entry point
├── modules/
│   ├── data_loader.py         # Load & validate data
│   ├── aggregations.py        # Ranking / grouping logic
│   └── charts.py              # Plotly chart builders
├── data/
│   └── transactions.csv       # Sample dataset — replace with your own
├── requirements.txt
├── .gitignore
├── Requirements_and_Design_Document.md   # Full requirements/design doc
└── README.md
```

## Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/dept-sales-analytics.git
cd dept-sales-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

## Using Your Own Data

Upload a CSV/Excel file from the sidebar with these columns:

| Column        | Description |
|---------------|--------------|
| `date`        | Transaction date (YYYY-MM-DD) |
| `department`  | e.g. Electronics, Apparel, Grocery |
| `customer`    | Customer name/ID |
| `product`     | Product name |
| `category`    | Product category |
| `type`        | `Credit` (sale) or `Debit` (refund/cost) |
| `amount`      | Transaction amount |

## Documentation

See [`Requirements_and_Design_Document.md`](./Requirements_and_Design_Document.md) for the full requirements, data model, architecture, and UI design.

## License

MIT (or your preferred license — add a `LICENSE` file).
