import pandas as pd
import numpy as np


def compute_kpis(df):
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_customers = df["Customer ID"].nunique()
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    avg_discount = df["Discount"].mean() * 100

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "avg_order_value": avg_order_value,
        "profit_margin": profit_margin,
        "avg_discount": avg_discount,
    }


def monthly_trends(df):
    monthly = df.groupby("YearMonth").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index()
    monthly = monthly.sort_values("YearMonth")
    monthly["Cumulative Sales"] = monthly["Sales"].cumsum()
    return monthly


def sales_by_category(df):
    return df.groupby("Category").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index().sort_values("Sales", ascending=False)


def sales_by_region(df):
    return df.groupby("Region").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index().sort_values("Sales", ascending=False)


def sales_by_segment(df):
    return df.groupby("Segment").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index().sort_values("Sales", ascending=False)


def top_products(df, n=10):
    return df.groupby("Product Name").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index().sort_values("Sales", ascending=False).head(n)


def top_customers(df, n=10):
    return df.groupby(["Customer ID", "Customer Name"]).agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
    ).reset_index().sort_values("Sales", ascending=False).head(n)


def profit_by_subcategory(df):
    return df.groupby("Sub-Category").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
    ).reset_index().sort_values("Profit", ascending=False)


def sales_forecast(df, periods=6):
    monthly = df.groupby("YearMonth")["Sales"].sum().reset_index()
    monthly = monthly.set_index("YearMonth").sort_index()

    if len(monthly) < periods * 2:
        return None

    monthly["MA3"] = monthly["Sales"].rolling(3).mean()
    monthly["MA6"] = monthly["Sales"].rolling(6).mean()

    last_values = monthly["Sales"].values
    forecast = []
    for i in range(periods):
        avg = np.mean(last_values[-3:])
        forecast.append(avg)
        last_values = np.append(last_values, avg)

    last_date = monthly.index[-1]
    forecast_dates = pd.date_range(
        start=last_date + pd.DateOffset(months=1),
        periods=periods,
        freq="MS"
    )

    return pd.DataFrame({
        "YearMonth": forecast_dates,
        "Sales": forecast,
        "Type": "Forecast"
    }), monthly.reset_index()
