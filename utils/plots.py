import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


THEME = {
    "bg": "#0e1117",
    "card": "#1a1d2e",
    "accent": "#00e676",
    "accent2": "#7c4dff",
    "text": "#e0e0e0",
    "colors": px.colors.sequential.Viridis,
}

COLORS = {
    "Technology": "#00e676",
    "Furniture": "#7c4dff",
    "Office Supplies": "#ffb300",
    "East": "#00e676",
    "West": "#7c4dff",
    "Central": "#ffb300",
    "South": "#ff5252",
    "Consumer": "#00e676",
    "Corporate": "#7c4dff",
    "Home Office": "#ffb300",
}


def style_fig(fig):
    fig.update_layout(
        paper_bgcolor=THEME["bg"],
        plot_bgcolor=THEME["bg"],
        font=dict(color=THEME["text"], size=11),
        margin=dict(l=40, r=20, t=40, b=40),
        hovermode="x unified",
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02,
            xanchor="right", x=1, font=dict(size=10)
        ),
    )
    fig.update_xaxes(gridcolor="#2a2d3e", zerolinecolor="#2a2d3e")
    fig.update_yaxes(gridcolor="#2a2d3e", zerolinecolor="#2a2d3e")
    return fig


def plot_monthly_trend(monthly_df, forecast_df=None):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=monthly_df["YearMonth"], y=monthly_df["Sales"],
        mode="lines+markers", name="Actual Sales",
        line=dict(color=THEME["accent"], width=3),
        marker=dict(size=6, color=THEME["accent"]),
    ))
    fig.add_trace(go.Bar(
        x=monthly_df["YearMonth"], y=monthly_df["Profit"],
        name="Profit", yaxis="y2",
        marker=dict(color=THEME["accent2"], opacity=0.3),
    ))
    if forecast_df is not None:
        fig.add_trace(go.Scatter(
            x=forecast_df["YearMonth"], y=forecast_df["Sales"],
            mode="lines+markers", name="Forecast",
            line=dict(color="#ff5252", width=3, dash="dash"),
            marker=dict(size=6, color="#ff5252"),
        ))
    fig.update_layout(
        yaxis=dict(title="Sales ($)", side="left"),
        yaxis2=dict(
            title="Profit ($)", overlaying="y", side="right",
            showgrid=False,
        ),
        title=dict(text="Monthly Sales & Profit Trend", x=0.5),
    )
    return style_fig(fig)


def plot_category_sales(df):
    fig = px.bar(
        df, x="Category", y=["Sales", "Profit"],
        barmode="group", color_discrete_map={
            "Sales": THEME["accent"], "Profit": THEME["accent2"]
        },
        labels={"value": "Amount ($)", "Category": ""},
    )
    fig.update_layout(title=dict(text="Sales & Profit by Category", x=0.5))
    return style_fig(fig)


def plot_region_sales(df):
    fig = go.Figure()
    colors_list = [COLORS.get(r, THEME["accent"]) for r in df["Region"]]
    fig.add_trace(go.Bar(
        x=df["Region"], y=df["Sales"],
        name="Sales", marker_color=colors_list,
        text=df["Sales"].apply(lambda x: f"${x:,.0f}"),
        textposition="outside",
    ))
    fig.update_layout(
        title=dict(text="Sales by Region", x=0.5),
        yaxis=dict(title="Sales ($)"),
    )
    return style_fig(fig)


def plot_segment_pie(df):
    fig = px.pie(
        df, values="Sales", names="Segment",
        title="Sales by Customer Segment",
        hole=0.4,
        color_discrete_map={
            "Consumer": THEME["accent"],
            "Corporate": THEME["accent2"],
            "Home Office": "#ffb300",
        },
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    return style_fig(fig)


def plot_profit_subcategory(df):
    colors_list = [THEME["accent"] if v >= 0 else "#ff5252" for v in df["Profit"]]
    fig = go.Figure(go.Bar(
        x=df["Sub-Category"], y=df["Profit"],
        marker_color=colors_list,
        text=df["Profit"].apply(lambda x: f"${x:,.0f}"),
        textposition="outside",
    ))
    fig.update_layout(
        title=dict(text="Profit by Sub-Category", x=0.5),
        xaxis=dict(tickangle=-45),
        yaxis=dict(title="Profit ($)"),
    )
    return style_fig(fig)


def plot_top_products(df):
    fig = px.bar(
        df, x="Sales", y="Product Name", orientation="h",
        color="Sales", color_continuous_scale=px.colors.sequential.Viridis,
        labels={"Sales": "Sales ($)", "Product Name": ""},
    )
    fig.update_layout(
        title=dict(text="Top Products by Sales", x=0.5),
        yaxis=dict(autorange="reversed"),
    )
    return style_fig(fig)


def plot_top_customers(df):
    fig = px.bar(
        df, x="Sales", y="Customer Name", orientation="h",
        color="Orders", color_continuous_scale=px.colors.sequential.Viridis,
        labels={"Sales": "Sales ($)", "Customer Name": "", "Orders": "Orders"},
    )
    fig.update_layout(
        title=dict(text="Top Customers by Sales", x=0.5),
        yaxis=dict(autorange="reversed"),
    )
    return style_fig(fig)


def plot_daily_sales_heatmap(df):
    df["DayOfWeek"] = df["Order Date"].dt.day_name()
    df["MonthName"] = df["Order Date"].dt.month_name()
    pivot = df.pivot_table(
        values="Sales", index="DayOfWeek", columns="MonthName",
        aggfunc="sum", fill_value=0
    )
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    pivot = pivot.reindex([d for d in day_order if d in pivot.index])
    fig = px.imshow(
        pivot, text_auto=".0f", aspect="auto",
        color_continuous_scale="Viridis",
        labels={"x": "Month", "y": "Day", "color": "Sales"},
    )
    fig.update_layout(title=dict(text="Sales Heatmap (Day × Month)", x=0.5))
    return style_fig(fig)
