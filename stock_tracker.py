import csv

def stock_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "AMZN": 185,
        "MSFT": 420,
        "META": 500,
        "NFLX": 620,
    }

    print("=" * 45)
    print("     Stock Portfolio Tracker")
    print("=" * 45)
    print("\nAvailable stocks and prices (USD):")
    for ticker, price in stock_prices.items():
        print(f"  {ticker:<8} ${price}")

    portfolio = []
    total = 0.0

    print("\nEnter your stock holdings (type 'done' to finish):")

    while True:
        ticker = input("\nStock ticker (e.g. AAPL): ").upper().strip()
        if ticker == "DONE":
            break
        if ticker not in stock_prices:
            print(f"'{ticker}' not found. Available: {', '.join(stock_prices)}")
            continue
        try:
            qty = int(input(f"Quantity of {ticker}: "))
            if qty <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        price = stock_prices[ticker]
        value = price * qty
        total += value
        portfolio.append({"ticker": ticker, "qty": qty, "price": price, "value": value})
        print(f"Added: {qty} x {ticker} @ ${price} = ${value:,.2f}")

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    print("\n" + "=" * 45)
    print("         Portfolio Summary")
    print("=" * 45)
    print(f"{'Stock':<10} {'Qty':<8} {'Price':>10} {'Value':>12}")
    print("-" * 45)
    for item in portfolio:
        print(f"{item['ticker']:<10} {item['qty']:<8} ${item['price']:>9} ${item['value']:>11,.2f}")
    print("-" * 45)
    print(f"{'TOTAL INVESTMENT':>30}  ${total:>11,.2f}")

    save = input("\nSave portfolio to CSV? (yes/no): ").lower()
    if save == "yes":
        filename = "portfolio_result.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["ticker", "qty", "price", "value"])
            writer.writeheader()
            writer.writerows(portfolio)
            writer.writerow({"ticker": "TOTAL", "qty": "", "price": "", "value": total})
        print(f"Portfolio saved to '{filename}'")

if __name__ == "__main__":
    stock_tracker()
