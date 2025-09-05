import streamlit as st

st.set_page_config(page_title="Analytics Dashboard", layout="wide")

import requests
import pandas as pd
import plotly.express as px


API_BASE_URL = "http://localhost:8000"

st.title("Analytics Dashboard")

# Sidebar menu
section = st.sidebar.selectbox("Select Section", ["Dashboard", "Dimensions", "Facts", "KPIs"])


def fetch_data(endpoint, params=None):
    url = f"{API_BASE_URL}{endpoint}"
    try:
        r = requests.get(url, params=params)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

if section == "Dimensions":
    st.header("Dimension Tables")
    dim_option = st.selectbox("Choose Dimension Model", ["Customers", "Products", "Categories"])
    limit = st.slider("Number of records", 10, 100, 50)
    
    if dim_option == "Customers":
        data = fetch_data("/v1/dimensions/customers", params={"limit": limit})
    elif dim_option == "Products":
        data = fetch_data("/v1/dimensions/products", params={"limit": limit})
    else:
        data = fetch_data("/v1/dimensions/categories", params={"limit": limit})
    
    if data:
        df = pd.DataFrame(data)
        st.dataframe(df)

elif section == "Facts":
    st.header("Fact Orders")
    limit = st.slider("Number of records", 10, 100, 5)
    data = fetch_data("/v1/facts/orders", params={"limit": limit})
    if data:
        df = pd.DataFrame(data)
        st.dataframe(df)

elif section == "KPIs":
    st.header("Key Performance Indicators")

    kpi_option = st.selectbox("Choose KPI", [
        "Monthly Revenue",
        "Customer Lifetime Value",
        "Top Selling Products",
        "Order Status Counts",
        "Monthly New Customers"
    ])
    
    if kpi_option == "Monthly Revenue":
        months_back = st.slider("Months Back", 1, 36, 12)
        data = fetch_data("/v1/kpis/monthly_revenue", params={"months_back": months_back})
        if data:
            df = pd.DataFrame(data)
            
            df["month"] = pd.to_datetime(df["month"])
            df["month_year"] = df["month"].dt.strftime("%b %Y")
            
            df.drop(columns=["month"], inplace=True)

            df.set_index("month_year", inplace=True)

            st.bar_chart(df["total_revenue"])
            st.dataframe(df)


    elif kpi_option == "Customer Lifetime Value":
        limit = st.slider("Top customers to show", 5, 100, 20)
        data = fetch_data("/v1/kpis/customer_lifetime_value", params={"limit": limit})
        if data:
            df = pd.DataFrame(data)
            st.bar_chart(df.set_index("customer_id")["total_spent"])
            st.dataframe(df)

    elif kpi_option == "Top Selling Products":
        limit = st.slider("Top products to show", 5, 50, 10)
        data = fetch_data("/v1/kpis/top_selling_products", params={"limit": limit})
        if data:
            df = pd.DataFrame(data)
            st.bar_chart(df.set_index("product_name")["total_quantity_sold"])
            st.dataframe(df)

    elif kpi_option == "Order Status Counts":
        data = fetch_data("/v1/kpis/order_status_counts")
        if data:
            df = pd.DataFrame(data)
            st.bar_chart(df.set_index("status")["orders_count"])
            st.dataframe(df)

    else:
        months_back = st.slider("Months Back", 1, 36, 12)
        data = fetch_data("/v1/kpis/monthly_new_customers", params={"months_back": months_back})
        if data:
            df = pd.DataFrame(data)

            df["month"] = pd.to_datetime(df["month"])
            df["month_year"] = df["month"].dt.strftime("%b %Y")

            df.drop(columns=["month"], inplace=True)

            df.set_index("month_year", inplace=True)

            st.bar_chart(df["new_customers"])
            st.dataframe(df)


elif section == "Dashboard":
    st.markdown("## 📊 Executive Dashboard")

    # ───────────────────── KPI CARDS ─────────────────────
    st.markdown("### 📌 Key Metrics Overview")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        data = fetch_data("/v1/kpis/order_status_counts")
        if data:
            total_orders = sum([item["orders_count"] for item in data])
            st.metric("🧾 Total Orders", total_orders)

    with col2:
        data = fetch_data("/v1/kpis/monthly_revenue", params={"months_back": 6})
        if data:
            df = pd.DataFrame(data)
            st.metric("💰 Total Revenue (6M)", f"${df['total_revenue'].sum():,.0f}")

    with col3:
        data = fetch_data("/v1/kpis/monthly_new_customers", params={"months_back": 1})
        if data:
            df = pd.DataFrame(data)
            st.metric("👥 New Customers", int(df.iloc[-1]["new_customers"]))

    with col4:
        data = fetch_data("/v1/kpis/top_selling_products", params={"limit": 1})
        if data:
            st.metric("🏆 Top Product", data[0]["product_name"])

    st.markdown("---")

    # ───────────────────── TRENDS ─────────────────────
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📈 Monthly Revenue Trend")
        data = fetch_data("/v1/kpis/monthly_revenue", params={"months_back": 12})
        if data:
            df = pd.DataFrame(data)
            df["month"] = pd.to_datetime(df["month"])
            df.sort_values("month", inplace=True)
            df.set_index("month", inplace=True)
            st.line_chart(df["total_revenue"])

    with col2:
        st.markdown("### 🌱 Customer Growth")
        data = fetch_data("/v1/kpis/monthly_new_customers", params={"months_back": 12})
        if data:
            df = pd.DataFrame(data)
            df["month"] = pd.to_datetime(df["month"])
            df.sort_values("month", inplace=True)
            df.set_index("month", inplace=True)
            st.area_chart(df["new_customers"])

    st.markdown("---")

    # ───────────────────── DISTRIBUTIONS ─────────────────────
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### 📦 Order Status Distribution")
        data = fetch_data("/v1/kpis/order_status_counts")
        if data:
            df = pd.DataFrame(data)
            st.plotly_chart(
                px.pie(df, names="status", values="orders_count", title="Order Status")
            )

    with col4:
        st.markdown("### 🛒 Top Selling Products")
        data = fetch_data("/v1/kpis/top_selling_products", params={"limit": 5})
        if data:
            df = pd.DataFrame(data)
            st.plotly_chart(
                px.bar(df, x="total_quantity_sold", y="product_name", orientation="h", title="Top Products")
            )

    st.markdown("---")

    # ───────────────────── TABLE ─────────────────────
    st.markdown("### 🧾 Recent Orders")
    data = fetch_data("/v1/facts/orders", params={"limit": 10})
    if data:
        df = pd.DataFrame(data)
        st.dataframe(df)
