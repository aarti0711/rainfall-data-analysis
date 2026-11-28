
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="India Rainfall Analysis Dashboard",
    page_icon="🌧️",
    layout="wide"
)

st.title("🌧️ India Rainfall Analysis Dashboard")
st.caption("Daily rainfall analysis across 20 Indian cities | 2016–2025")

# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    data = pd.read_csv("dataset/cleaned_rainfall.csv")

    data.columns = data.columns.str.strip()

    required = [
        "Year", "Month", "Day",
        "Location", "Rainfall_mm"
    ]

    missing = [
        col for col in required
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    for col in ["Year", "Month", "Day", "Rainfall_mm"]:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data = data.dropna(subset=required).copy()

    data["Year"] = data["Year"].astype(int)
    data["Month"] = data["Month"].astype(int)

    data["Date"] = pd.to_datetime(
        dict(
            year=data["Year"],
            month=data["Month"],
            day=data["Day"]
        ),
        errors="coerce"
    )

    data = data.dropna(subset=["Date"])

    month_names = {
        1: "January", 2: "February",
        3: "March", 4: "April",
        5: "May", 6: "June",
        7: "July", 8: "August",
        9: "September", 10: "October",
        11: "November", 12: "December"
    }

    data["Month_Name"] = data["Month"].map(month_names)

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()

# ==========================================
# 3. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

cities = sorted(df["Location"].unique())

selected_city = st.sidebar.selectbox(
    "Select City",
    ["All Cities"] + cities
)

years = sorted(df["Year"].unique())

selected_years = st.sidebar.select_slider(
    "Select Year Range",
    options=years,
    value=(years[0], years[-1])
)

start_year, end_year = selected_years

filtered_df = df[
    (df["Year"] >= start_year) &
    (df["Year"] <= end_year)
].copy()

if selected_city != "All Cities":
    filtered_df = filtered_df[
        filtered_df["Location"] == selected_city
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# ==========================================
# 4. CALCULATE SUMMARY VALUES
# ==========================================

yearly = (
    filtered_df.groupby(["Location", "Year"])["Rainfall_mm"]
    .sum()
    .reset_index(name="Annual_Rainfall")
)

monthly = (
    filtered_df.groupby(
        ["Location", "Year", "Month"]
    )["Rainfall_mm"]
    .sum()
    .reset_index(name="Monthly_Rainfall")
)

monthly["Month_Name"] = monthly["Month"].map(
    {
        1: "January", 2: "February",
        3: "March", 4: "April",
        5: "May", 6: "June",
        7: "July", 8: "August",
        9: "September", 10: "October",
        11: "November", 12: "December"
    }
)

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_average = (
    monthly.groupby("Month_Name")["Monthly_Rainfall"]
    .mean()
    .reindex(month_order)
    .dropna()
)

total_rainfall = filtered_df["Rainfall_mm"].sum()

average_annual = yearly["Annual_Rainfall"].mean()

wettest_month = monthly_average.idxmax()
driest_month = monthly_average.idxmin()

# ==========================================
# 5. KPI CARDS
# ==========================================

st.subheader("Rainfall Summary")

col1, col2, col3, col4 = st.columns(4)

scope = (
    selected_city
    if selected_city != "All Cities"
    else "all selected cities"
)

col1.metric(
    "Total Rainfall",
    f"{total_rainfall:,.1f} mm"
)

col2.metric(
    "Average Annual Rainfall",
    f"{average_annual:,.1f} mm"
)

col3.metric(
    "Wettest Month",
    wettest_month
)

col4.metric(
    "Driest Month",
    driest_month
)

st.caption(
    f"Selected scope: {scope} | "
    f"Years: {start_year}–{end_year}"
)

# ==========================================
# 6. YEARLY RAINFALL CHART
# ==========================================

st.subheader("Annual Rainfall Trend")

if selected_city == "All Cities":
    yearly_chart = (
        yearly.groupby("Year")["Annual_Rainfall"]
        .mean()
        .reset_index()
    )
    y_label = "Average Annual Rainfall per City (mm)"
else:
    yearly_chart = yearly.copy()
    y_label = "Annual Rainfall (mm)"

fig_yearly = px.bar(
    yearly_chart,
    x="Year",
    y="Annual_Rainfall",
    text_auto=".1f",
    title="Annual Rainfall by Year",
    labels={
        "Year": "Year",
        "Annual_Rainfall": y_label
    }
)

fig_yearly.update_traces(
    textposition="outside"
)

fig_yearly.update_layout(
    xaxis=dict(dtick=1),
    yaxis_title=y_label,
    template="plotly_white"
)

st.plotly_chart(
    fig_yearly,
    use_container_width=True
)

# ==========================================
# 7. MONTHLY RAINFALL CHART
# ==========================================

st.subheader("Average Monthly Rainfall")

monthly_chart = monthly_average.reset_index()

fig_monthly = px.bar(
    monthly_chart,
    x="Month_Name",
    y="Monthly_Rainfall",
    text_auto=".1f",
    title="Average Monthly Rainfall",
    labels={
        "Month_Name": "Month",
        "Monthly_Rainfall": "Average Monthly Rainfall (mm)"
    }
)

fig_monthly.update_traces(
    textposition="outside"
)

fig_monthly.update_layout(
    xaxis={
        "categoryorder": "array",
        "categoryarray": month_order
    },
    template="plotly_white"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

# ==========================================
# 8. CITY-WISE RAINFALL COMPARISON
# ==========================================

st.subheader("City-wise Average Annual Rainfall")

city_chart = (
    yearly.groupby("Location")["Annual_Rainfall"]
    .mean()
    .reset_index()
    .sort_values("Annual_Rainfall", ascending=False)
)

fig_city = px.bar(
    city_chart,
    x="Location",
    y="Annual_Rainfall",
    text_auto=".1f",
    title="Average Annual Rainfall by City",
    labels={
        "Location": "City",
        "Annual_Rainfall": "Average Annual Rainfall (mm)"
    }
)

fig_city.update_traces(
    textposition="outside"
)

fig_city.update_layout(
    xaxis_tickangle=-45,
    template="plotly_white"
)

st.plotly_chart(
    fig_city,
    use_container_width=True
)

# ==========================================
# 9. SEASONAL RAINFALL PIE CHART
# ==========================================

st.subheader("Seasonal Rainfall Distribution")

def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    return "Post-Monsoon"

filtered_df["Season"] = filtered_df["Month"].apply(get_season)

seasonal_chart = (
    filtered_df.groupby("Season")["Rainfall_mm"]
    .sum()
    .reset_index(name="Total_Rainfall")
)

fig_season = px.pie(
    seasonal_chart,
    names="Season",
    values="Total_Rainfall",
    title="Seasonal Rainfall Distribution",
    hole=0.35
)

fig_season.update_traces(
    textinfo="label+percent",
    hovertemplate=(
        "%{label}<br>"
        "Rainfall: %{value:.1f} mm<br>"
        "Share: %{percent}"
        "<extra></extra>"
    )
)

st.plotly_chart(
    fig_season,
    use_container_width=True
)

# ==========================================
# 10. FILTERED DATA TABLE
# ==========================================

st.subheader("Filtered Rainfall Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 11. DOWNLOAD FILTERED DATA
# ==========================================

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_rainfall_data.csv",
    mime="text/csv"
)

st.success("Rainfall dashboard loaded successfully!")
