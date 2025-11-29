import mysql.connector
from faker import Faker
import random

# CONFIGURATION
DB_CONFIG = {
    'host': 'localhost',
    'user': 'student',        # The new user you just made
    'password': 'password123', # The new password
    'database': 'big_data_assignment'
}
BATCH_SIZE = 10000
TOTAL_ROWS = 1000000

fake = Faker()


def generate_data():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute("SET FOREIGN_KEY_CHECKS=0;")

    print("Starting data generation...")

    # 1. Generate Customers
    print(f"Generating {TOTAL_ROWS} customers...")
    sql = "INSERT INTO customers (first_name, last_name, email, country, created_at) VALUES (%s, %s, %s, %s, %s)"
    batch = []
    for i in range(TOTAL_ROWS):
        # Added [:50] to cut the string if it's too long
        batch.append(
            (fake.first_name(), fake.last_name(), fake.email(), fake.country()[:50], fake.date_time_this_decade()))
        if len(batch) == BATCH_SIZE:
            cursor.executemany(sql, batch)
            conn.commit()
            batch = []
            print(f"Inserted {i + 1} customers...")

    # 2. Generate Orders
    print(f"Generating {TOTAL_ROWS} orders...")
    sql = "INSERT INTO orders (customer_id, order_date, status, total_amount) VALUES (%s, %s, %s, %s)"
    batch = []
    for i in range(TOTAL_ROWS):
        # Random customer ID between 1 and TOTAL_ROWS
        cust_id = random.randint(1, TOTAL_ROWS)
        batch.append((cust_id, fake.date_time_this_year(), random.choice(['PENDING', 'SHIPPED', 'DELIVERED']),
                      round(random.uniform(10, 500), 2)))
        if len(batch) == BATCH_SIZE:
            cursor.executemany(sql, batch)
            conn.commit()
            batch = []
            print(f"Inserted {i + 1} orders...")

    # 3. Generate Order Details
    print(f"Generating {TOTAL_ROWS} order details...")
    sql = "INSERT INTO order_details (order_id, product_name, quantity, price_per_unit) VALUES (%s, %s, %s, %s)"
    batch = []
    for i in range(TOTAL_ROWS):
        # Random order ID between 1 and TOTAL_ROWS
        ord_id = random.randint(1, TOTAL_ROWS)
        batch.append((ord_id, fake.word(), random.randint(1, 5), round(random.uniform(5, 100), 2)))
        if len(batch) == BATCH_SIZE:
            cursor.executemany(sql, batch)
            conn.commit()
            batch = []
            print(f"Inserted {i + 1} details...")

    cursor.execute("SET FOREIGN_KEY_CHECKS=1;")
    cursor.close()
    conn.close()
    print("Data generation complete!")


if __name__ == "__main__":
    generate_data()