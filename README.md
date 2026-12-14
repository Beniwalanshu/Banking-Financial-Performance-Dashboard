# 🏦 Banking & Financial Performance Dashboard (Power BI)

An end-to-end **Power BI Financial Analytics solution** tracking retail & MSME loan disbursements, deposit mobilization, Net Interest Income (NII), Net Interest Margin (NIM), CIBIL credit quality, and Non-Performing Asset (NPA) risk across 3,000 banking accounts in India.

![Dashboard Preview](images/dashboard_preview.png)

---

## 🎯 Business Objectives
1. **Loan & Deposit Growth:** Monitor Total Loan Disbursement (₹ Crores), Total Deposit Balances, and Loan-to-Deposit Ratio (LDR %) across regions and branches.
2. **Profitability & Margin Analysis:** Track Interest Income, Cost of Funds, Net Interest Income (NII), and Net Interest Margin (NIM %).
3. **Credit Risk & NPA Monitoring:** Identify Gross NPA %, 30+ DPD overdue accounts, and default sensitivity across CIBIL score brackets.
4. **Segment & Product Mix:** Compare performance across `Home Loan`, `Personal Loan`, `Auto Loan`, `Business MSME Loan`, and `Education Loan`.

---

## 📊 Key KPIs & DAX Measures Implemented
- **Total Loan Disbursed (₹):** Total sanctioned retail and MSME credit volume.
- **Net Interest Income (NII):** Interest earned minus cost of funds.
- **Net Interest Margin (NIM %):** `DIVIDE([Net Interest Income (NII)], [Total Loan Disbursed], 0)`
- **Loan-to-Deposit Ratio (LDR %):** Measures liquidity balance between lending and deposits.
- **Gross NPA Ratio %:** Share of defaulted loan principal in the total loan book.
- **Average CIBIL Score:** Portfolio-wide borrower creditworthiness indicator.

---

## 🔍 Key Insights Discovered
- **Portfolio Composition:** **Home Loans** anchor the largest share of loan book value at lower interest spreads (~8.4%–9.6%), while **Personal** and **MSME Loans** drive higher interest yields.
- **Credit Risk Correlation:** Borrowers with **CIBIL scores below 650** show over **2x higher NPA probability**, making credit-tier filtering essential for risk mitigation.
- **Regional Performance:** Metro branches (**Mumbai Fort, Bengaluru MG Road, Delhi CP, Gurugram Cyber City**) lead both high-value loan disbursements and deposit mobilization.

---

## 🛠️ Tools & Tech Stack
- **BI & Visualization:** Microsoft Power BI Desktop, DAX, Power Query
- **Data Engineering & Preview:** Python (`pandas`, `numpy`, `matplotlib`)
- **Dataset:** 3,000 structured Indian banking records (`data/banking_financial_data.csv`)

---

## 📂 Repository Structure
- `data/banking_financial_data.csv` — Retail & MSME loan/deposit dataset
- `dax/dax_measures.dax` — Custom DAX measures for NII, NIM%, LDR%, and Gross NPA%
- `scripts/generate_data_and_preview.py` — Reproducible data & chart generator
- `images/dashboard_preview.png` — Visual preview of loan book & NPA breakdown

---

## 👤 Author
**Ashwarya Kumar**  
Aspiring Data Analyst | Python • SQL • Power BI • Excel  
[GitHub Profile](https://github.com/Beniwalanshu)