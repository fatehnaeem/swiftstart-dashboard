import pandas as pd
import sqlite3
from datetime import datetime
import numpy as np

DB_FILE = 'swiftstart.db'


def get_connection():
    """Create database connection"""
    return sqlite3.connect(DB_FILE)


def get_bookings_over_time():
    """
    Get booking count over time aggregated by date
    
    Returns:
        DataFrame with columns: date, booking_count
    """
    conn = get_connection()
    query = """
    SELECT DATE(date) as date, COUNT(*) as booking_count
    FROM bookings
    GROUP BY DATE(date)
    ORDER BY date ASC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    df['date'] = pd.to_datetime(df['date'])
    return df


def get_top_services(limit=10):
    """
    Get top services by booking count
    
    Args:
        limit: Number of top services to return
    
    Returns:
        DataFrame with columns: service_type, booking_count, revenue
    """
    conn = get_connection()
    query = f"""
    SELECT 
        service_type, 
        COUNT(*) as booking_count,
        ROUND(SUM(price_usd), 2) as revenue
    FROM bookings
    GROUP BY service_type
    ORDER BY booking_count DESC
    LIMIT {limit}
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def get_revenue_by_month():
    """
    Get revenue aggregated by month
    
    Returns:
        DataFrame with columns: year_month, revenue, booking_count
    """
    conn = get_connection()
    query = """
    SELECT 
        strftime('%Y-%m', date) as year_month,
        ROUND(SUM(price_usd), 2) as revenue,
        COUNT(*) as booking_count
    FROM bookings
    GROUP BY strftime('%Y-%m', date)
    ORDER BY year_month ASC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    df['year_month'] = pd.to_datetime(df['year_month'])
    return df


def get_user_countries(limit=15):
    """
    Get top countries by booking count
    
    Args:
        limit: Number of top countries to return
    
    Returns:
        DataFrame with columns: user_country, booking_count, revenue, avg_price
    """
    conn = get_connection()
    query = f"""
    SELECT 
        user_country,
        COUNT(*) as booking_count,
        ROUND(SUM(price_usd), 2) as revenue,
        ROUND(AVG(price_usd), 2) as avg_price
    FROM bookings
    GROUP BY user_country
    ORDER BY booking_count DESC
    LIMIT {limit}
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def get_bookings_by_status():
    """
    Get booking count and revenue by status
    
    Returns:
        DataFrame with columns: status, booking_count, revenue, avg_price
    """
    conn = get_connection()
    query = """
    SELECT 
        status,
        COUNT(*) as booking_count,
        ROUND(SUM(price_usd), 2) as revenue,
        ROUND(AVG(price_usd), 2) as avg_price
    FROM bookings
    GROUP BY status
    ORDER BY booking_count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def get_kpi_metrics():
    """
    Get key performance indicators
    
    Returns:
        Dictionary with: total_booking, total_revenue, avg_booking_value, daily_avg
    """
    conn = get_connection()
    
    # Total bookings and revenue
    query_totals = """
    SELECT 
        COUNT(*) as total_bookings,
        ROUND(SUM(price_usd), 2) as total_revenue,
        ROUND(AVG(price_usd), 2) as avg_booking_value
    FROM bookings
    """
    df_totals = pd.read_sql_query(query_totals, conn)
    
    # Daily average
    query_daily = """
    SELECT 
        COUNT(*) / (
            (julianday(MAX(date)) - julianday(MIN(date))) + 1
        ) as daily_avg_bookings
    FROM bookings
    """
    df_daily = pd.read_sql_query(query_daily, conn)
    conn.close()
    
    return {
        'total_bookings': int(df_totals['total_bookings'].iloc[0]),
        'total_revenue': float(df_totals['total_revenue'].iloc[0]),
        'avg_booking_value': float(df_totals['avg_booking_value'].iloc[0]),
        'daily_avg_bookings': float(df_daily['daily_avg_bookings'].iloc[0])
    }


def get_bookings_by_date_range(start_date, end_date):
    """
    Get bookings filtered by date range
    
    Args:
        start_date: Start date (datetime or string 'YYYY-MM-DD')
        end_date: End date (datetime or string 'YYYY-MM-DD')
    
    Returns:
        DataFrame with matching bookings
    """
    conn = get_connection()
    
    if isinstance(start_date, datetime):
        start_date = start_date.strftime('%Y-%m-%d')
    if isinstance(end_date, datetime):
        end_date = end_date.strftime('%Y-%m-%d')
    
    query = """
    SELECT *
    FROM bookings
    WHERE date BETWEEN ? AND ?
    ORDER BY date DESC
    """
    df = pd.read_sql_query(query, conn, params=(start_date, end_date))
    conn.close()
    return df


if __name__ == "__main__":
    # Test the functions
    print("Testing analytics functions...\n")
    
    print("KPI Metrics:")
    metrics = get_kpi_metrics()
    for key, value in metrics.items():
        print(f"  {key}: {value}")
    
    print("\nTop Services:")
    print(get_top_services())
    
    print("\nRevenue by Month:")
    print(get_revenue_by_month())
    
    print("\nTop Countries:")
    print(get_user_countries())
