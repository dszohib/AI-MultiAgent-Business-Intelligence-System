import os

from generate_data import generate_company_data
from train_model import train_bi_model
from generate_report import generate_executive_report


def run_pipeline():
    print("🚀 Running AI Multi-Agent Business Intelligence Pipeline...\n")

    # Step 1: Generate Data
    if not os.path.exists("data/company_data.csv"):
        generate_company_data()

    # Step 2: Train Model
    train_bi_model()

    # Step 3: Generate Report
    generate_executive_report()

    print("\n✅ Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
