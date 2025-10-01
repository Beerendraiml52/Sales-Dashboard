import faker
import pandas as pd
import random

# Initialize Faker
fake = faker.Faker()

# Generate 100 rows of dummy data
data = []
for _ in range(100):
    name = fake.name()
    email = fake.email()
    address = fake.address().replace('\n', ', ')
    date = fake.date()
    number = random.randint(1000, 9999)
    product = fake.word().capitalize()
    data.append([name, email, address, date, number, product])

# Create a DataFrame
df = pd.DataFrame(data, columns=["Name", "Email", "Address", "Date", "Number", "Product"])

# Show the first few rows
print(df.head())

# Optionally save to CSV
df.to_csv("dummy_data.csv", index=False)
