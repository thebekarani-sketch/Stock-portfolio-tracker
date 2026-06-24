stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)
choice = input("Do you want to add a new stock? (yes/no): ").lower()

while choice == "yes":
    stock_name = input("Enter stock name: ").upper()
    stock_price = float(input("Enter stock price: "))

    stock_prices[stock_name] = stock_price

    choice = input("Add another stock? (yes/no): ").lower()