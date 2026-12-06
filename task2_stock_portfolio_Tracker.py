stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("=== STOCK PORTFOLIO TRACKER ===")

while True:
    stock = input("Enter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock name!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Enter a valid number!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n=== YOUR PORTFOLIO ===")

for stock, quantity in portfolio.items():

    value = stock_prices[stock] * quantity

    total_investment += value

    print(stock, ":", quantity, "shares =", value)

print("-------------------------")
print("Total Investment =", total_investment)
print("Thank you!")