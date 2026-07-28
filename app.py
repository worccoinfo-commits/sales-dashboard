import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.data_loader import load_data, get_filter_options
from utils.analytics import (
    compute_kpis, monthly_trends, sales_by_category,
    sales_by_region, sales_by_segment, top_products,
    top_customers, profit_by_subcategory, sales_forecast,
)
from utils.plots import (
    plot_monthly_trend, plot_category_sales, plot_region_sales,
    plot_segment_pie, plot_profit_subcategory, plot_top_products,
    plot_top_customers, plot_daily_sales_heatmap,
)


@st.cache_data(ttl=3600)
def cached_load():
    return load_data()


@st.cache_data(ttl=3600)
def cached_filters():
    return get_filter_options()


df = cached_load()
filters = cached_filters()


st.markdown("""
<style>
    .kpi-card {
        background: #1a1d2e;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        border: 1px solid #2a2d3e;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: 700;
        color: #00e676;
    }
    .kpi-label {
        font-size: 12px;
        color: #888;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }
    .kpi-profit { color: #7c4dff; }
    .kpi-orders { color: #ffb300; }
    .kpi-blue { color: #4fc3f7; }
    .stApp { background: #0e1117; }
    section[data-testid="stSidebar"] { background: #1a1d2e; }
    div[data-testid="stMetricValue"] { font-size: 24px; }
</style>
""", unsafe_allow_html=True)

st.title(" Sales Analytics Dashboard")
st.caption(f"Dataset: Superstore | {df['Order Date'].min().year} - {df['Order Date'].max().year} | {len(df):,} transactions")

st.sidebar.header("Filters")
st.sidebar.markdown("---")

date_range = st.sidebar.date_input(
    "Date Range",
    value=(filters["min_date"], filters["max_date"]),
    min_value=filters["min_date"],
    max_value=filters["max_date"],
)
start_date, end_date = date_range if len(date_range) == 2 else (filters["min_date"], filters["max_date"])

regions = st.sidebar.multiselect("Region", filters["regions"], default=[])
categories = st.sidebar.multiselect("Category", filters["categories"], default=[])
segments_filter = st.sidebar.multiselect("Segment", filters["segments"], default=[])

if st.sidebar.button("Reset Filters", use_container_width=True):
    st.rerun()

filtered = df.copy()
if start_date:
    filtered = filtered[filtered["Order Date"] >= pd.Timestamp(start_date)]
if end_date:
    filtered = filtered[filtered["Order Date"] <= pd.Timestamp(end_date)]
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
if categories:
    filtered = filtered[filtered["Category"].isin(categories)]
if segments_filter:
    filtered = filtered[filtered["Segment"].isin(segments_filter)]

kpis = compute_kpis(filtered)

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">${kpis['total_sales']:,.0f}</div>
        <div class="kpi-label">Total Sales</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value kpi-profit">${kpis['total_profit']:,.0f}</div>
        <div class="kpi-label">Total Profit</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value kpi-orders">{kpis['total_orders']:,}</div>
        <div class="kpi-label">Orders</div>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value kpi-blue">{kpis['profit_margin']:.1f}%</div>
        <div class="kpi-label">Profit Margin</div>
    </div>""", unsafe_allow_html=True)
with col5:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">${kpis['avg_order_value']:.0f}</div>
        <div class="kpi-label">Avg Order Value</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs([" Trends & Forecast", " Categories & Regions", " Customers & Products", " Insights"])

with tab1:
    col_left, col_right = st.columns([3, 2])
    with col_left:
        monthly = monthly_trends(filtered)
        forecast_result = sales_forecast(filtered)
        if forecast_result:
            forecast_df, hist_df = forecast_result
            fig = plot_monthly_trend(hist_df, forecast_df)
        else:
            fig = plot_monthly_trend(monthly)
        st.plotly_chart(fig, use_container_width=True)
    with col_right:
        heatmap = plot_daily_sales_heatmap(filtered)
        st.plotly_chart(heatmap, use_container_width=True)

    st.subheader("Monthly Performance")
    display = monthly.copy()
    display["Sales"] = display["Sales"].apply(lambda x: f"${x:,.0f}")
    display["Profit"] = display["Profit"].apply(lambda x: f"${x:,.0f}")
    display["YearMonth"] = display["YearMonth"].dt.strftime("%Y-%m")
    st.dataframe(display, use_container_width=True, hide_index=True)

with tab2:
    col_left, col_right = st.columns(2)
    with col_left:
        fig = plot_category_sales(sales_by_category(filtered))
        st.plotly_chart(fig, use_container_width=True)
    with col_right:
        fig = plot_region_sales(sales_by_region(filtered))
        st.plotly_chart(fig, use_container_width=True)

    col_left, col_right = st.columns(2)
    with col_left:
        fig = plot_segment_pie(sales_by_segment(filtered))
        st.plotly_chart(fig, use_container_width=True)
    with col_right:
        fig = plot_profit_subcategory(profit_by_subcategory(filtered))
        st.plotly_chart(fig, use_container_width=True)

with tab3:
    col_left, col_right = st.columns(2)
    with col_left:
        fig = plot_top_products(top_products(filtered))
        st.plotly_chart(fig, use_container_width=True)
    with col_right:
        fig = plot_top_customers(top_customers(filtered))
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Customers")
    cust_df = top_customers(filtered)
    cust_df["Sales"] = cust_df["Sales"].apply(lambda x: f"${x:,.0f}")
    cust_df["Profit"] = cust_df["Profit"].apply(lambda x: f"${x:,.0f}")
    st.dataframe(cust_df, use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Key Business Insights")

    total_customers = kpis["total_customers"]
    total_orders = kpis["total_orders"]
    avg_sales_per_customer = kpis["total_sales"] / total_customers if total_customers > 0 else 0
    repurchase_rate = (total_orders / total_customers) if total_customers > 0 else 0

    col_left, col_right = st.columns(2)
    with col_left:
        st.markdown("**Sales Performance**")
        st.markdown(f"""
        - Total revenue of **${kpis['total_sales']:,.0f}** across {total_orders:,} orders
        - Average order value: **${kpis['avg_order_value']:.0f}**
        - Profit margin: **{kpis['profit_margin']:.1f}%**
        - Average discount applied: **{kpis['avg_discount']:.1f}%**
        """)

        st.markdown("**Customer Metrics**")
        st.markdown(f"""
        - {total_customers:,} unique customers placed {total_orders:,} orders
        - Avg sales per customer: **${avg_sales_per_customer:,.0f}**
        - Orders per customer: **{repurchase_rate:.1f}**
        """)

    with col_right:
        cat_data = sales_by_category(filtered)
        best_cat = cat_data.iloc[0]
        st.markdown("**Top Performing Category**")
        st.markdown(f"""
        - **{best_cat['Category']}**: ${best_cat['Sales']:,.0f} in sales
        - Profit from this category: ${best_cat['Profit']:,.0f}
        """)

        region_data = sales_by_region(filtered)
        best_region = region_data.iloc[0]
        st.markdown("**Top Performing Region**")
        st.markdown(f"""
        - **{best_region['Region']}**: ${best_region['Sales']:,.0f} in sales
        - Orders from this region: {best_region['Orders']:,}
        """)

        if forecast_result:
            expected = forecast_df["Sales"].sum()
            st.markdown("**6-Month Forecast**")
            st.markdown(f"""
            - Expected revenue next 6 months: **${expected:,.0f}**
            - Monthly average: **${expected/6:,.0f}**
            """)

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"<small>Data: {len(filtered):,} of {len(df):,} rows | "
    f"Built with Streamlit + Plotly</small>",
    unsafe_allow_html=True
)
