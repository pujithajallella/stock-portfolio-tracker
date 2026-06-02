# =============================================================
#                ADVANCED STOCK PORTFOLIO TRACKER
# =============================================================

from datetime import datetime

# Current Date & Time
now = datetime.now()

# =============================================================
# Stock Market Data
# =============================================================

stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 140,
    "MICROSOFT": 330,
    "AMAZON": 145,
    "NETFLIX": 400,
    "NVIDIA": 520,
    "META": 310,
    "ADOBE": 490,
    "INTEL": 38,
    "ORACLE": 125,
    "IBM": 160,
    "SONY": 92,
    "SAMSUNG": 75,
    "SPOTIFY": 210,
    "UBER": 68,
    "PAYPAL": 72,
    "ZOOM": 65,
    "INFOSYS": 150,
    "RELIANCE": 210,
    "TATA": 400
}

# =============================================================
# Variables
# =============================================================

total_investment = 0
total_profit = 0
total_shares = 0

purchase_history = []

transaction_id = 1001

# =============================================================
# Heading
# =============================================================

print("\n============================================================")
print("                STOCK PORTFOLIO TRACKER")
print("============================================================")

print("\nWelcome to Your Smart Investment Manager")
print("Date & Time :", now.strftime("%d-%m-%Y %H:%M:%S"))

# =============================================================
# Budget Input
# =============================================================

budget = float(input("\nEnter your investment budget: $"))

# =============================================================
# Display Available Stocks
# =============================================================

print("\nAVAILABLE STOCKS")
print("------------------------------------------------------------")

for stock, price in stock_prices.items():
    print(f"{stock:<12} : ${price}")

print("------------------------------------------------------------")

# =============================================================
# Number of Purchases
# =============================================================

num = int(input("\nHow many stocks do you want to purchase? "))

# =============================================================
# Purchase Loop
# =============================================================

for i in range(num):

    print(f"\nPurchase {i+1}")
    print("------------------------------------------------------------")

    # Stock Input
    stock_name = input("Enter stock name: ").upper()

    # Stock Validation
    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        # Quantity Validation
        if quantity <= 0:
            print("Invalid quantity! Please enter a positive value.")
            continue

        # Stock Price
        price = stock_prices[stock_name]

        # Total Amount
        amount = quantity * price

        # Budget Validation
        if amount > budget:
            print("\nInsufficient budget!")
            continue

        # Expected Growth
        growth = float(input("Expected growth percentage: "))

        # Profit Calculation
        expected_profit = round((amount * growth) / 100, 2)

        # Future Value
        future_value = round(amount + expected_profit, 2)

        # Risk Analysis
        if growth >= 20:
            risk = "High"
        elif growth >= 10:
            risk = "Medium"
        else:
            risk = "Low"

        # Update Variables
        budget -= amount

        total_investment += amount
        total_profit += expected_profit
        total_shares += quantity

        # Save Purchase History
        purchase_history.append(
            f"TXN{transaction_id} | "
            f"{stock_name} | "
            f"Qty:{quantity} | "
            f"Invested:${amount} | "
            f"Profit:${expected_profit}"
        )

        # =====================================================
        # Receipt Section
        # =====================================================

        print("\n============================================================")
        print("                      STOCK RECEIPT")
        print("============================================================")

        print(f"Transaction ID      : TXN{transaction_id}")
        print(f"Stock Name          : {stock_name}")
        print(f"Share Price         : ${price}")
        print(f"Quantity Purchased  : {quantity}")
        print(f"Investment Amount   : ${amount}")
        print(f"Expected Profit     : ${expected_profit}")
        print(f"Estimated Value     : ${future_value}")
        print(f"Risk Level          : {risk}")
        print(f"Remaining Budget    : ${budget}")

        print("============================================================")

        # Increase Transaction ID
        transaction_id += 1

    else:
        print("\nStock not available in portfolio!")

# =============================================================
# Final Summary
# =============================================================

print("\n============================================================")
print("                    INVESTMENT SUMMARY")
print("============================================================")

for item in purchase_history:
    print(item)

print("------------------------------------------------------------")

print(f"Total Shares Purchased : {total_shares}")
print(f"Total Investment       : ${total_investment}")
print(f"Expected Total Profit  : ${round(total_profit, 2)}")
print(f"Remaining Budget       : ${budget}")

print("============================================================")

# =============================================================
# Save Report to File
# =============================================================

with open("investment_report.txt", "w") as file:

    file.write("ADVANCED STOCK PORTFOLIO REPORT\n")
    file.write("====================================================\n")

    file.write(
        f"Date & Time : "
        f"{now.strftime('%d-%m-%Y %H:%M:%S')}\n\n"
    )

    for item in purchase_history:
        file.write(item + "\n")

    file.write("----------------------------------------------------\n")

    file.write(
        f"Total Shares Purchased : {total_shares}\n"
    )

    file.write(
        f"Total Investment       : ${total_investment}\n"
    )

    file.write(
        f"Expected Total Profit  : ${round(total_profit, 2)}\n"
    )

    file.write(
        f"Remaining Budget       : ${budget}\n"
    )

print("\nInvestment report saved successfully!")
print("Thank you for using Stock Portfolio Tracker!")