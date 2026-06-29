# Task 2: Stock Portfolio Tracker - CodeAlpha

# Stock Portfolio Tracker - Simple Version
print("=== STOCK PORTFOLIO TRACKER ===")

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when finished\n")

portfolio = {}
total = 0

while True:
    stock = input("Enter stock symbol: ").upper()

    if stock == 'DONE':
        break

    if stock not in stock_prices:
        print("Stock not available. Try again.")
        continue

    qty = int(input(f"Enter quantity for {stock}: "))

    if stock in portfolio:
        portfolio[stock] += qty
    else:
        portfolio[stock] = qty

print("\n=== YOUR PORTFOLIO ===")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total += value
    print(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment = ${total}")