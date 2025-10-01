
import pandas as pd
from faker import Faker

fake = Faker()
Faker.seed(42)

# Generate 10,000 rows of dummy data
num_rows = 10000
data = {
    "Full Name": [fake.name() for _ in range(num_rows)],
    "Email": [fake.email() for _ in range(num_rows)],
    "Phone Number": [fake.phone_number() for _ in range(num_rows)],
    "City": [fake.city() for _ in range(num_rows)],
}

df = pd.DataFrame(data)

# Save to Excel
df.to_excel("dummy_data_10000.xlsx", index=False)
