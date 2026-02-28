def evaluate_rules(data):

    risks = []

    # Cash Deposit Risk
    if data.cash_deposits > 200000 and data.annual_income < 500000:
        risks.append(
            "High cash deposit compared to declared income."
        )

    # Foreign Asset Disclosure
    if data.foreign_assets and not data.itr_filed:
        risks.append(
            "Foreign assets present but ITR not filed."
        )

    # High Value Transaction
    if data.high_value_transactions > 1000000:
        risks.append(
            "High value transaction may trigger scrutiny."
        )

    # TDS mismatch
    if data.annual_income > 250000 and data.tds_deducted == 0:
        risks.append(
            "Income taxable but no TDS deducted."
        )

    return risks
