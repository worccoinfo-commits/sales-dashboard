# Sales Analytics Dashboard

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com)

An interactive sales analytics dashboard built with Streamlit and Plotly. Visualizes 10,000+ transactions from the Superstore dataset with KPI cards, trend analysis, category breakdowns, customer insights, and sales forecasting.

## Features

- **KPI Dashboard** — Total Sales, Profit, Orders, Profit Margin, Avg Order Value
- **Monthly Trends** — Sales & profit over time with 6-month forecast
- **Category Analysis** — Sales & profit by category, sub-category
- **Regional Performance** — Sales by geographic region
- **Customer Insights** — Top customers, segment analysis
- **Product Analysis** — Top-selling products
- **Sales Heatmap** — Day-of-week × month patterns
- **Interactive Filters** — Date range, region, category, segment

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

## Deploy to Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "Deploy" → select this repo → `app.py` as entry point
5. Your dashboard is live at a public URL

## Dataset

Superstore dataset (Sample - Superstore.csv) — 9,994 transactions from 2014-2017 with 21 features including sales, profit, customer segments, product categories, and geographic regions.
