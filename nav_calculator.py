from decimal import Decimal

def calculate_nav(
    investment_value,
    cash,
    receivables,
    liabilities,
    accrued_expenses,
    management_fees
):
    total_assets = (
        Decimal(str(investment_value))
        + Decimal(str(cash))
        + Decimal(str(receivables))
    )

    total_liabilities = (
        Decimal(str(liabilities))
        + Decimal(str(accrued_expenses))
        + Decimal(str(management_fees))
    )

    nav = total_assets - total_liabilities

    return {
        "Total Assets": total_assets,
        "Total Liabilities": total_liabilities,
        "Net Asset Value": nav
    }


if __name__ == "__main__":

    result = calculate_nav(
        investment_value=10000000,
        cash=2000000,
        receivables=500000,
        liabilities=1000000,
        accrued_expenses=200000,
        management_fees=300000
    )

    print("NAV Calculation Report")
    print("----------------------")

    for key, value in result.items():
        print(f"{key}: {value:,.2f}")
