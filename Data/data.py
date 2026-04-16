import faker
import random
import csv
from datetime import datetime, timedelta

class Data:
    def __init__(self):
        self.faker = faker.Faker()

    def get_random_name(self):
        return self.faker.name()    
    
    def get_random_email(self):
        return self.faker.email()
    
    def get_random_phone_number(self):
        return self.faker.phone_number()
    
    def get_random_address(self):
        return self.faker.address()
    
    def get_random_company(self):
        return self.faker.company()


def generate_bookings_csv(filename='bookings.csv', num_rows=500):
    """
    Generate mock bookings data and save to CSV for Swiftstart.net
    
    Args:
        filename: Output CSV filename
        num_rows: Number of booking records to generate
    """
    
    services = [
        "Foundation Tier",
        "Mid Tier",
        "Premium Tier",
        "Custom Tier",
        "Custom Legal Services",
        "Specialized Academic Support",
        "Family Visa Advisory",
        "Concierge Services"
    ]
    
    statuses = ["Completed", "Pending", "Cancelled", "In Progress"]
    
    countries = [
        "USA", "UK", "Canada", "Australia", "India", "Germany", "France",
        "Japan", "China", "Brazil", "Mexico", "UAE", "Singapore", "Hong Kong",
        "Netherlands", "Spain", "Italy", "Sweden", "South Korea", "Pakistan"
    ]
    
    # Generate dates spanning 6 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)
    
    data = []
    
    for booking_id in range(1, num_rows + 1):
        random_days = random.randint(0, 180)
        booking_date = start_date + timedelta(days=random_days)
        
        row = {
            'booking_id': booking_id,
            'date': booking_date.strftime('%Y-%m-%d'),
            'service_type': random.choice(services),
            'user_country': random.choice(countries),
            'status': random.choice(statuses),
            'price_usd': round(random.uniform(50, 500), 2)
        }
        data.append(row)
    
    # Write to CSV
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['booking_id', 'date', 'service_type', 'user_country', 'status', 'price_usd']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(data)
    
    print(f"Generated {num_rows} bookings in {filename}")


if __name__ == "__main__":
    generate_bookings_csv()