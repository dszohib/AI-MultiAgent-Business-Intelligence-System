import pandas as pd

def sales_agent(df):
    total_revenue = df["revenue"].sum()
    growth_avg = df["customer_growth"].mean()

    insight = f"""
📌 SALES AGENT REPORT
- Total Revenue: {total_revenue:.2f}
- Average Customer Growth Rate: {growth_avg:.3f}

Recommendation:
- Focus marketing campaigns in high-growth regions.
- Improve customer onboarding for better retention.
"""
    return insight


def hr_agent(df):
    avg_satisfaction = df["employee_satisfaction"].mean()
    avg_attrition = df["attrition_rate"].mean()

    insight = f"""
📌 HR AGENT REPORT
- Avg Employee Satisfaction: {avg_satisfaction:.2f}/5
- Avg Attrition Rate: {avg_attrition:.3f}

Recommendation:
- Improve work culture and incentives.
- Conduct retention interviews in high attrition teams.
"""
    return insight


def finance_agent(df):
    total_expenses = df["expenses"].sum()
    total_profit = (df["revenue"] - df["expenses"]).sum()

    insight = f"""
📌 FINANCE AGENT REPORT
- Total Expenses: {total_expenses:.2f}
- Total Profit: {total_profit:.2f}

Recommendation:
- Reduce unnecessary operational costs.
- Improve budgeting for departments with low profit margins.
"""
    return insight


def operations_agent(df):
    avg_tickets = df["support_tickets"].mean()

    insight = f"""
📌 OPERATIONS AGENT REPORT
- Avg Support Tickets: {avg_tickets:.2f}

Recommendation:
- Automate customer support.
- Improve IT systems to reduce ticket volume.
"""
    return insight
