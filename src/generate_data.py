import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_company_data(output_path="data/company_data.csv", rows=500):
    np.random.seed(42)

    departments = ["Sales", "HR", "Finance", "Operations", "IT"]
    regions = ["India", "UAE", "USA", "UK", "Germany"]

    start_date = datetime(2024, 1, 1)

    data = []
    for _ in range(rows):
        date = start_date + timedelta(days=np.random.randint(0, 365))
        department = np.random.choice(departments)
        region = np.random.choice(regions)

        revenue = round(np.random.uniform(5000, 50000), 2)
        expenses = round(revenue * np.random.uniform(0.4, 0.9), 2)

        employee_satisfaction = round(np.random.uniform(1.0, 5.0), 2)
        attrition_rate = round(np.random.uniform(0.0, 0.2), 3)

        customer_growth = round(np.random.uniform(-0.05, 0.2), 3)
        support_tickets = np.random.randint(5, 150)

        data.append([
            date.strftime("%Y-%m-%d"),
            department,
            region,
            revenue,
            expenses,
            employee_satisfaction,
            attrition_rate,
            customer_growth,
            support_tickets
        ])

    df = pd.DataFrame(data, columns=[
        "date", "department", "region", "revenue", "expenses",
        "employee_satisfaction", "attrition_rate",
        "customer_growth", "support_tickets"
    ])

    os.makedirs("data", exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"✅ Dataset generated successfully: {output_path}")

if __name__ == "__main__":
    generate_company_data()
