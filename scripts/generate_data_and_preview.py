import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(108)
random.seed(108)

os.makedirs("data", exist_ok=True)
os.makedirs("images", exist_ok=True)

n_rows = 3000

branches = [
    ("Mumbai Fort", "Mumbai", "West"),
    ("Bengaluru MG Road", "Bengaluru", "South"),
    ("Delhi Connaught Place", "Delhi NCR", "North"),
    ("Hyderabad Banjara Hills", "Hyderabad", "South"),
    ("Pune Camp", "Pune", "West"),
    ("Chennai Anna Salai", "Chennai", "South"),
    ("Gurugram Cyber City", "Gurugram", "North"),
    ("Ahmedabad Navrangpura", "Ahmedabad", "West"),
    ("Kolkata Park Street", "Kolkata", "East"),
    ("Jaipur MI Road", "Jaipur", "North"),
]

loan_types = {
    "Home Loan": (1800000, 7500000, 8.4, 9.6, 180, 0.018),
    "Personal Loan": (100000, 1200000, 11.5, 16.5, 36, 0.055),
    "Auto Loan": (400000, 1800000, 8.9, 11.2, 60, 0.028),
    "Business MSME Loan": (500000, 4500000, 10.5, 14.8, 84, 0.048),
    "Education Loan": (300000, 2000000, 9.2, 11.8, 96, 0.024),
}

segments = ["Salaried", "Self-Employed", "MSME Business", "Senior Citizen"]
seg_weights = [0.52, 0.25, 0.16, 0.07]

account_types = ["Savings", "Salary", "Current", "Fixed Deposit"]
acc_weights = [0.44, 0.28, 0.16, 0.12]

start_date = pd.to_datetime("2025-01-01")
end_date = pd.to_datetime("2026-11-30")
days_span = (end_date - start_date).days

records = []
for i in range(1, n_rows + 1):
    txn_id = f"BNK-{20260000 + i}"
    cust_id = f"CUS-{5000 + random.randint(1, 1400)}"
    disb_date = start_date + pd.Timedelta(days=random.randint(0, days_span))

    branch, city, region = random.choice(branches)
    segment = random.choices(segments, weights=seg_weights, k=1)[0]
    acc_type = random.choices(account_types, weights=acc_weights, k=1)[0]

    l_type = random.choices(
        list(loan_types.keys()),
        weights=[0.28, 0.27, 0.18, 0.18, 0.09],
        k=1,
    )[0]
    min_amt, max_amt, min_rate, max_rate, tenure_m, base_npa_prob = loan_types[l_type]

    loan_amount = round(random.uniform(min_amt, max_amt), -3)
    interest_rate = round(random.uniform(min_rate, max_rate), 2)
    deposit_balance = round(random.uniform(25000, 1500000), -2)

    # Credit score (CIBIL range 580 - 850)
    credit_score = int(np.clip(np.random.normal(735, 55), 580, 850))
    if credit_score < 650:
        npa_prob = base_npa_prob * 2.4
    elif credit_score > 760:
        npa_prob = base_npa_prob * 0.45
    else:
        npa_prob = base_npa_prob

    roll = random.random()
    if roll < npa_prob:
        loan_status = "NPA (Default)"
    elif roll < npa_prob + 0.07:
        loan_status = "Overdue (30+ DPD)"
    elif roll < npa_prob + 0.25:
        loan_status = "Closed"
    else:
        loan_status = "Active"

    # Annual interest income & operating cost
    annual_interest_income = round(loan_amount * (interest_rate / 100.0) * 0.65, 2)
    cost_of_funds = round(loan_amount * 0.042, 2)
    provision_loss = round(loan_amount * 0.35, 2) if loan_status == "NPA (Default)" else 0.0
    net_interest_income = round(annual_interest_income - cost_of_funds, 2)
    net_profit = round(net_interest_income - (provision_loss * 0.20), 2)

    records.append([
        txn_id,
        disb_date.strftime("%Y-%m-%d"),
        cust_id,
        segment,
        branch,
        city,
        region,
        acc_type,
        l_type,
        loan_amount,
        deposit_balance,
        interest_rate,
        tenure_m,
        credit_score,
        loan_status,
        annual_interest_income,
        cost_of_funds,
        net_interest_income,
        net_profit,
    ])

columns = [
    "Loan_ID", "Disbursement_Date", "Customer_ID", "Customer_Segment",
    "Branch_Name", "City", "Region", "Account_Type", "Loan_Category",
    "Loan_Amount_INR", "Deposit_Balance_INR", "Interest_Rate_Pct",
    "Tenure_Months", "CIBIL_Score", "Loan_Status",
    "Interest_Income_INR", "Cost_Of_Funds_INR",
    "Net_Interest_Income_INR", "Net_Profit_INR"
]

df = pd.DataFrame(records, columns=columns)
df.to_csv("data/banking_financial_data.csv", index=False)
print(f"Saved data/banking_financial_data.csv ({len(df)} rows)")

# Generate dark-theme financial preview chart for README
fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=150)
fig.patch.set_facecolor("#0B1120")

loan_by_cat = df.groupby("Loan_Category")["Loan_Amount_INR"].sum().sort_values() / 1e7
axes[0].barh(loan_by_cat.index, loan_by_cat.values, color="#10B981", height=0.55)
axes[0].set_title("Total Loan Disbursement by Category (₹ Crores)", color="white", fontsize=11, fontweight="bold", pad=12)
axes[0].set_facecolor("#111827")
axes[0].tick_params(colors="#CBD5E1")
for spine in axes[0].spines.values():
    spine.set_color("#1E293B")
for idx, val in enumerate(loan_by_cat.values):
    axes[0].text(val + 1.5, idx, f"₹{val:.1f} Cr", va="center", color="white", fontsize=9)

status_counts = df["Loan_Status"].value_counts()
colors = ["#06B6D4", "#3B82F6", "#F59E0B", "#EF4444"]
axes[1].pie(
    status_counts.values,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=135,
    colors=colors,
    textprops={"color": "white", "fontsize": 9},
    wedgeprops={"width": 0.45, "edgecolor": "#0B1120"},
)
axes[1].set_title("Loan Portfolio Health & NPA Distribution", color="white", fontsize=11, fontweight="bold", pad=12)

plt.tight_layout()
plt.savefig("images/dashboard_preview.png", facecolor=fig.get_facecolor())
print("Saved images/dashboard_preview.png")