import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from analytics import (
    get_bookings_over_time,
    get_top_services,
    get_revenue_by_month,
    get_user_countries,
    get_bookings_by_status,
    get_kpi_metrics,
    get_bookings_by_date_range
)

# Page configuration
st.set_page_config(
    page_title="Swiftstart Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("📊 Swiftstart Analytics Dashboard")
st.markdown("Real-time booking and revenue analytics for Swiftstart.net")

# Sidebar - Date range filter
st.sidebar.header("Filters")
st.sidebar.markdown("---")

col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input(
        "Start Date",
        value=datetime(2025, 10, 17),
        key="start_date"
    )
with col2:
    end_date = st.date_input(
        "End Date",
        value=datetime.now(),
        key="end_date"
    )

st.sidebar.markdown("---")

# Get KPI metrics
metrics = get_kpi_metrics()

# Display KPI cards
st.header("Key Performance Indicators")
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    st.metric(
        "Total Bookings",
        f"{metrics['total_bookings']:,}",
        delta=None,
        delta_color="normal"
    )

with kpi_col2:
    st.metric(
        "Total Revenue",
        f"${metrics['total_revenue']:,.2f}",
        delta=None,
        delta_color="normal"
    )

with kpi_col3:
    st.metric(
        "Avg Booking Value",
        f"${metrics['avg_booking_value']:.2f}",
        delta=None,
        delta_color="normal"
    )

with kpi_col4:
    st.metric(
        "Daily Avg Bookings",
        f"{metrics['daily_avg_bookings']:.1f}",
        delta=None,
        delta_color="normal"
    )

st.markdown("---")

# Bookings over time
st.header("Bookings Trend Over Time")
bookings_time = get_bookings_over_time()

fig_time = go.Figure()
fig_time.add_trace(go.Scatter(
    x=bookings_time['date'],
    y=bookings_time['booking_count'],
    mode='lines+markers',
    name='Bookings',
    line=dict(color='#1f77b4', width=2),
    fill='tozeroy',
    fillcolor='rgba(31, 119, 180, 0.2)'
))

fig_time.update_layout(
    title="Daily Booking Count",
    xaxis_title="Date",
    yaxis_title="Number of Bookings",
    hovermode='x unified',
    template='plotly_white',
    height=400
)

st.plotly_chart(fig_time, use_container_width=True)

# Revenue by month
st.header("Revenue by Month")
revenue_month = get_revenue_by_month()

fig_revenue = go.Figure(data=[
    go.Bar(
        x=revenue_month['year_month'],
        y=revenue_month['revenue'],
        name='Revenue',
        marker_color='#2ca02c',
        hovertemplate='<b>%{x|%B %Y}</b><br>Revenue: $%{y:,.2f}<extra></extra>'
    )
])

fig_revenue.update_layout(
    title="Monthly Revenue",
    xaxis_title="Month",
    yaxis_title="Revenue (USD)",
    template='plotly_white',
    height=400,
    showlegend=False
)

st.plotly_chart(fig_revenue, use_container_width=True)

# Two column layout for services and countries
col1, col2 = st.columns(2)

# Top services
with col1:
    st.header("Top Services")
    top_services = get_top_services(limit=8)
    
    fig_services = px.bar(
        top_services,
        x='booking_count',
        y='service_type',
        orientation='h',
        title="Bookings by Service Type",
        labels={'booking_count': 'Number of Bookings', 'service_type': 'Service'},
        category_orders={'service_type': top_services['service_type'].tolist()},
        color='booking_count',
        color_continuous_scale='Blues'
    )
    
    fig_services.update_layout(
        height=400,
        template='plotly_white',
        showlegend=False
    )
    
    st.plotly_chart(fig_services, use_container_width=True)

# Top countries
with col2:
    st.header("Top Countries")
    top_countries = get_user_countries(limit=10)
    
    fig_countries = px.bar(
        top_countries,
        x='booking_count',
        y='user_country',
        orientation='h',
        title="Bookings by Country",
        labels={'booking_count': 'Number of Bookings', 'user_country': 'Country'},
        category_orders={'user_country': top_countries['user_country'].tolist()},
        color='revenue',
        color_continuous_scale='Greens'
    )
    
    fig_countries.update_layout(
        height=400,
        template='plotly_white',
        showlegend=True
    )
    
    st.plotly_chart(fig_countries, use_container_width=True)

# Booking status breakdown
st.header("Booking Status Distribution")
status_data = get_bookings_by_status()

fig_status = go.Figure(data=[
    go.Pie(
        labels=status_data['status'],
        values=status_data['booking_count'],
        hole=.3,
        marker=dict(colors=['#ff7f0e', '#2ca02c', '#d62728', '#9467bd']),
        hovertemplate='<b>%{label}</b><br>Bookings: %{value}<br>%{percent}<extra></extra>'
    )
])

fig_status.update_layout(
    title="Bookings by Status",
    template='plotly_white',
    height=450
)

st.plotly_chart(fig_status, use_container_width=True)

# Data table section
st.header("Detailed Data Explorer")
st.markdown("View raw booking data filtered by date range")

filtered_data = get_bookings_by_date_range(start_date, end_date)

# Display metrics for filtered data
filtered_col1, filtered_col2, filtered_col3 = st.columns(3)
with filtered_col1:
    st.metric("Filtered Bookings", len(filtered_data))
with filtered_col2:
    st.metric("Filtered Revenue", f"${filtered_data['price_usd'].sum():,.2f}")
with filtered_col3:
    st.metric("Avg Value", f"${filtered_data['price_usd'].mean():.2f}")

# Display data table
st.dataframe(
    filtered_data.style.format({
        'price_usd': '${:,.2f}'
    }),
    use_container_width=True,
    height=400
)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 12px;'>
    Swiftstart Analytics Dashboard | Data updated in real-time from swiftstart.db
    </div>
    """,
    unsafe_allow_html=True
)
