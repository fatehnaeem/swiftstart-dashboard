# Swiftstart Analytics Dashboard

A real-time analytics dashboard for **Swiftstart.net** - a student consultation and support platform.

## 📊 Features

- **KPI Cards**: Total bookings, revenue, average booking value, daily average
- **Time Series Chart**: Booking trends over 6 months
- **Revenue Analysis**: Monthly revenue breakdown
- **Service Analytics**: Top services by booking count and revenue  
- **Geographic Insights**: Bookings by country with revenue data
- **Status Distribution**: Pie chart showing booking statuses
- **Date Range Filter**: Filter data dynamically
- **Data Explorer**: View detailed booking records with filtering

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Visualization**: Plotly
- **Backend**: Python, SQLite3, Pandas
- **Data Generation**: Faker

## 📁 Project Structure

```
swiftstart-dashboard/
├── Data/
│   ├── data.py           # Mock data generation script
│   ├── create_db.py      # Load CSV into SQLite
│   └── bookings.csv      # 500 rows of booking data
├── analytics.py          # Analytics functions
├── app.py               # Streamlit dashboard
├── swiftstart.db        # SQLite database
├── requirements.txt     # Dependencies
└── README.md            # This file
```

## 🚀 Quick Start

### Local Development

1. **Clone/Download the repository**
```bash
cd swiftstart-dashboard
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Generate mock data (if needed)**
```bash
python Data/data.py
```

4. **Create the database**
```bash
python Data/create_db.py
```

5. **Run the dashboard**
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📈 Data Schema

**bookings table** columns:
- `booking_id`: Unique identifier
- `date`: Booking date (6-month range: Oct 2025 - Apr 2026)
- `service_type`: Foundation Tier, Mid Tier, Premium Tier, Custom Tier, or specialized services
- `user_country`: Student's country
- `status`: Pending, Completed, In Progress, Cancelled
- `price_usd`: Service price in USD ($50-$500)

**Sample Statistics:**
- Total Bookings: 500
- Total Revenue: $135,195
- Average Booking Value: $270
- Daily Average: ~2.8 bookings

## 🌐 Deploy to Streamlit Community Cloud

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit: Swiftstart Analytics Dashboard"
git remote add origin https://github.com/YOUR_USERNAME/swiftstart-dashboard.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud
1. Go to [Streamlit Community Cloud](https://share.streamlit.io/)
2. Click **"New App"**
3. Select your GitHub repo: `swiftstart-dashboard`
4. Select branch: `main`
5. Select main file: `app.py`
6. Click **"Deploy"**

Your app will be live at: `https://share.streamlit.io/YOUR_USERNAME/swiftstart-dashboard/main/app.py`

### Step 3: Share Your URL
Add the deployed URL to your CV/portfolio!

## 📊 Dashboard Sections

### KPI Cards
Quick overview of key metrics:
- Total bookings across all time
- Total revenue generated
- Average value per booking
- Daily booking average

### Bookings Trend Chart
Interactive line chart showing daily booking volume with:
- Hover details
- Zoom & pan capabilities
- Date range selection

### Revenue Analysis
Monthly revenue breakdown with:
- Column chart visualization
- Month-over-month trends
- Booking count correlation

### Top Services
Horizontal bar chart showing:
- Premium Tier leading (76 bookings)
- Service popularity distribution
- Top 8 services displayed

### Top Countries
Geographic distribution with:
- Country-wise booking counts
- Revenue heatmap coloring
- Top 10 countries

### Status Distribution
Donut chart showing:
- Pending bookings (138)
- Cancelled bookings (131)
- Completed bookings (118)
- In Progress (113)

### Data Explorer
Raw data table with:
- Date range filtering
- Filtered statistics
- Searchable & sortable columns

## 🔧 Customization

### Change Mock Data Size
Edit `Data/data.py`:
```python
generate_bookings_csv(filename='bookings.csv', num_rows=1000)  # Change 500 to desired count
```

### Modify Date Range
Edit `app.py` in the sidebar section:
```python
start_date = st.date_input("Start Date", value=datetime(2025, 10, 17))
end_date = st.date_input("End Date", value=datetime.now())
```

### Add New Metrics
Create new functions in `analytics.py` and call them in `app.py`

## 📝 Sample Queries

All directly available through analytics functions. Examples:
```python
from analytics import get_kpi_metrics, get_top_services, get_revenue_by_month

# Get KPIs
kpis = get_kpi_metrics()

# Get top services
services = get_top_services(limit=10)

# Get monthly revenue
revenue = get_revenue_by_month()
```

## 🐛 Troubleshooting

**Issue**: Database not found
- *Solution*: Run `python Data/create_db.py` to recreate the database

**Issue**: Missing dependencies
- *Solution*: Run `pip install -r requirements.txt`

**Issue**: Port 8501 already in use
- *Solution*: Run with `streamlit run app.py --server.port 8502`

## 📚 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Documentation](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [SQLite Tutorial](https://www.sqlite.org/tutorial.html)

## 📄 License

This project is created for portfolio/educational purposes.

---

**Ready to showcase this on your CV?** 
1. Deploy to Streamlit Community Cloud
2. Add the live link to your portfolio
3. Include this repo in your GitHub profile

