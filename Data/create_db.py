import pandas as pd
import sqlite3
import os

def create_database(csv_file='bookings.csv', db_file='swiftstart.db'):
    """
    Load CSV data into SQLite database and run sample queries
    
    Args:
        csv_file: Path to the CSV file with booking data
        db_file: Path to create/use for SQLite database
    """
    
    # Read CSV into DataFrame
    print(f"Reading {csv_file}...")
    df = pd.read_csv(csv_file)
    print(f"Loaded {len(df)} records\n")
    
    # Connect to SQLite database (creates if doesn't exist)
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    
    # Drop existing table if it exists (for fresh load)
    cursor.execute('DROP TABLE IF EXISTS bookings')
    
    # Load DataFrame into SQLite
    df.to_sql('bookings', conn, index=False, if_exists='replace')
    print(f"Created 'bookings' table in {db_file}\n")
    
    # Query 1: Service type counts
    print("=" * 60)
    print("Query 1: Bookings by Service Type")
    print("=" * 60)
    query1 = """
    SELECT service_type, COUNT(*) as booking_count
    FROM bookings
    GROUP BY service_type
    ORDER BY booking_count DESC
    """
    df1 = pd.read_sql_query(query1, conn)
    print(df1.to_string(index=False))
    print()
    
    # Query 2: Bookings by date
    print("=" * 60)
    print("Query 2: Bookings by Date")
    print("=" * 60)
    query2 = """
    SELECT DATE(date) as booking_date, COUNT(*) as daily_count
    FROM bookings
    GROUP BY DATE(date)
    ORDER BY booking_date DESC
    """
    df2 = pd.read_sql_query(query2, conn)
    print(df2.to_string(index=False))
    print()
    
    # Additional analytics
    print("=" * 60)
    print("Query 3: Booking Status Summary")
    print("=" * 60)
    query3 = """
    SELECT status, COUNT(*) as count, ROUND(AVG(price_usd), 2) as avg_price
    FROM bookings
    GROUP BY status
    ORDER BY count DESC
    """
    df3 = pd.read_sql_query(query3, conn)
    print(df3.to_string(index=False))
    print()
    
    # Query 4: Top countries by bookings
    print("=" * 60)
    print("Query 4: Top 10 Countries by Bookings")
    print("=" * 60)
    query4 = """
    SELECT user_country, COUNT(*) as booking_count, ROUND(AVG(price_usd), 2) as avg_price
    FROM bookings
    GROUP BY user_country
    ORDER BY booking_count DESC
    LIMIT 10
    """
    df4 = pd.read_sql_query(query4, conn)
    print(df4.to_string(index=False))
    print()
    
    # Close connection
    conn.close()
    print(f"Database connection closed. Data saved in {db_file}")


if __name__ == "__main__":
    create_database()
