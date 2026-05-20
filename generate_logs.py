import pandas as pd
import random
from faker import Faker

fake = Faker()

ips = []
pages = ["/home", "/about", "/products", "/login", "/checkout", "/contact"]
status_codes = [200, 200, 200, 404, 500]

data = []

# Generate 100000 logs
for _ in range(100000):
    ip = fake.ipv4()
    page = random.choice(pages)
    status = random.choice(status_codes)

    data.append([ip, page, status])

df = pd.DataFrame(data, columns=["IP", "Page", "Status"])

df.to_csv("logs.csv", index=False)

print("100000 logs generated successfully!")