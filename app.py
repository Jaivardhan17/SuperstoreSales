from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


DATA_PATH = Path(__file__).resolve().parent / "SuperStoreOrders.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load and clean the superstore sales data."""
    df = pd.read_csv(DATA_PATH)
    
    # Parse dates
    for col in ["order_date", "ship_date"]:
        df[col] = df[col].astype(str).str.replace("-", "/", regex=False)
        df[col] = pd.to_datetime(df[col], format="%d/%m/%Y", errors="coerce")
    
    # Clean numeric columns
    if df["sales"].dtype == object:
        df["sales"] = df["sales"].astype(str).str.replace(",", "", regex=False)
    
    for col in ["sales", "discount", "profit", "shipping_cost"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    
    # Drop invalid rows
    df = df.dropna(subset=["sales", "order_date"])
    
    return df


def format_currency(value: float) -> str:
    """Format value as currency."""
    return f"${value:,.0f}"


def format_pct(value: float) -> str:
    """Format value as percentage."""
    return f"{value * 100:.1f}%"


# Page configuration
st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide")

st.title("📊 Superstore Sales Analytics Dashboard")
st.caption("Comprehensive sales performance analysis with interactive visualizations")

# Load data
df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Filter by date range
if len(date_range) == 2:
    filtered_df = df[(df["order_date"].dt.date >= date_range[0]) & 
                     (df["order_date"].dt.date <= date_range[1])]
else:
    filtered_df = df

# Filter by region (if available)
if "region" in filtered_df.columns:
    regions = filtered_df["region"].unique()
    selected_regions = st.sidebar.multiselect(
        "Region",
        options=regions,
        default=regions
    )
    filtered_df = filtered_df[filtered_df["region"].isin(selected_regions)]

# Filter by segment (if available)
if "segment" in filtered_df.columns:
    segments = filtered_df["segment"].unique()
    selected_segments = st.sidebar.multiselect(
        "Customer Segment",
        options=segments,
        default=segments
    )
    filtered_df = filtered_df[filtered_df["segment"].isin(selected_segments)]

# Key Metrics
st.header("Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["sales"].sum()
total_profit = filtered_df["profit"].sum()
total_orders = len(filtered_df)
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

col1.metric("Total Sales", format_currency(total_sales))
col2.metric("Total Profit", format_currency(total_profit))
col3.metric("Number of Orders", f"{total_orders:,}")
col4.metric("Profit Margin", format_pct(profit_margin / 100))

# Sales Trend
st.header("Sales Trends")
daily_sales = filtered_df.groupby(filtered_df["order_date"].dt.date).agg({
    "sales": "sum",
    "profit": "sum",
    "quantity": "sum"
}).reset_index()
daily_sales.columns = ["Date", "Sales", "Profit", "Quantity"]

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=daily_sales["Date"],
    y=daily_sales["Sales"],
    name="Sales",
    mode="lines",
    line=dict(color="#1f77b4", width=2)
))
fig_trend.add_trace(go.Scatter(
    x=daily_sales["Date"],
    y=daily_sales["Profit"],
    name="Profit",
    mode="lines",
    line=dict(color="#2ca02c", width=2),
    yaxis="y2"
))
fig_trend.update_layout(
    title="Sales & Profit Over Time",
    xaxis_title="Date",
    yaxis_title="Sales ($)",
    yaxis2=dict(title="Profit ($)", overlaying="y", side="right"),
    hovermode="x unified",
    height=400,
    template="plotly_white"
)
st.plotly_chart(fig_trend, use_container_width=True)

# Category Analysis
if "category" in filtered_df.columns:
    col1, col2 = st.columns(2)
    
    with col1:
        category_sales = filtered_df.groupby("category").agg({
            "sales": "sum"
        }).reset_index().sort_values("sales", ascending=True)
        
        fig_category_sales = px.bar(
            category_sales,
            x="sales",
            y="category",
            title="Sales by Category",
            labels={"sales": "Sales ($)", "category": "Category"},
            color="sales",
            color_continuous_scale="Blues",
            orientation="h"
        )
        fig_category_sales.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_category_sales, use_container_width=True)
    
    with col2:
        category_profit = filtered_df.groupby("category").agg({
            "profit": "sum"
        }).reset_index().sort_values("profit", ascending=True)
        
        fig_category_profit = px.bar(
            category_profit,
            x="profit",
            y="category",
            title="Profit by Category",
            labels={"profit": "Profit ($)", "category": "Category"},
            color="profit",
            color_continuous_scale="Greens",
            orientation="h"
        )
        fig_category_profit.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_category_profit, use_container_width=True)

# Regional Performance
if "region" in filtered_df.columns:
    st.header("Regional Performance")
    col1, col2 = st.columns(2)
    
    with col1:
        region_data = filtered_df.groupby("region").agg({
            "sales": "sum",
            "profit": "sum",
            "order_date": "count"
        }).reset_index()
        region_data.columns = ["region", "sales", "profit", "orders"]
        region_data = region_data.sort_values("sales", ascending=False)
        
        fig_region_sales = px.bar(
            region_data,
            x="region",
            y="sales",
            title="Sales by Region",
            labels={"sales": "Sales ($)", "region": "Region"},
            color="sales",
            color_continuous_scale="Viridis"
        )
        fig_region_sales.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_region_sales, use_container_width=True)
    
    with col2:
        fig_region_profit = px.bar(
            region_data,
            x="region",
            y="profit",
            title="Profit by Region",
            labels={"profit": "Profit ($)", "region": "Region"},
            color="profit",
            color_continuous_scale="RdYlGn"
        )
        fig_region_profit.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_region_profit, use_container_width=True)

# Segment Analysis
if "segment" in filtered_df.columns:
    st.header("Customer Segment Analysis")
    segment_data = filtered_df.groupby("segment").agg({
        "sales": "sum",
        "profit": "sum",
        "quantity": "sum",
        "order_date": "count"
    }).reset_index()
    segment_data.columns = ["segment", "sales", "profit", "quantity", "orders"]
    
    fig_segment = px.pie(
        segment_data,
        values="sales",
        names="segment",
        title="Sales Distribution by Customer Segment",
        hole=0.3
    )
    fig_segment.update_layout(height=450)
    st.plotly_chart(fig_segment, use_container_width=True)

# Profitability Analysis
st.header("Profitability Analysis")

if "sub_category" in filtered_df.columns:
    subcategory_profit = filtered_df.groupby("sub_category").agg({
        "sales": "sum",
        "profit": "sum"
    }).reset_index()
    subcategory_profit["profit_margin"] = (
        subcategory_profit["profit"] / subcategory_profit["sales"] * 100
    )
    subcategory_profit = subcategory_profit.sort_values("profit", ascending=True).tail(10)
    
    fig_subcategory = px.bar(
        subcategory_profit,
        x="profit",
        y="sub_category",
        title="Top 10 Subcategories by Profit",
        labels={"profit": "Profit ($)", "sub_category": "Subcategory"},
        color="profit_margin",
        color_continuous_scale="RdYlGn",
        hover_data={"profit_margin": ":.1f"},
        orientation="h"
    )
    fig_subcategory.update_layout(height=400)
    st.plotly_chart(fig_subcategory, use_container_width=True)

# Discount Impact
st.header("Discount Impact Analysis")
filtered_df["discount_pct"] = filtered_df["discount"] * 100

discount_analysis = filtered_df.groupby(
    pd.cut(filtered_df["discount_pct"], bins=[-0.1, 0, 5, 10, 15, 50])
).agg({
    "sales": ["sum", "count"],
    "profit": "sum"
}).reset_index()

discount_analysis.columns = ["discount_range", "sales", "orders", "profit"]
discount_analysis["discount_range"] = discount_analysis["discount_range"].astype(str)

fig_discount = px.bar(
    discount_analysis,
    x="discount_range",
    y=["sales", "profit"],
    title="Impact of Discount on Sales and Profit",
    labels={"discount_range": "Discount Range (%)", "value": "Amount ($)"},
    barmode="group"
)
fig_discount.update_layout(height=400)
st.plotly_chart(fig_discount, use_container_width=True)

# Data Table
st.header("Detailed Data View")
st.dataframe(
    filtered_df.sort_values("order_date", ascending=False).head(20),
    use_container_width=True,
    hide_index=True
)

# Summary Statistics
st.sidebar.header("Summary Statistics")
st.sidebar.metric("Total Records", len(filtered_df))
st.sidebar.metric("Date Range", f"{date_range[0]} to {date_range[1]}")
if "region" in filtered_df.columns:
    st.sidebar.metric("Regions", filtered_df["region"].nunique())
if "category" in filtered_df.columns:
    st.sidebar.metric("Categories", filtered_df["category"].nunique())
