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

total_investment = 0

num_stocks = int(input("How many stocks do you own? "))

for i in range(num_stocks):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
    else:
        print("Stock not found in the available stocks.")
        add_stock = input("Do you want to add this stock to the available stocks? (yes/no): ").lower()
        if add_stock == "yes":
            stock_price = float(input("Enter stock price: "))
            stock_prices[stock_name] = stock_price
            investment = stock_prices[stock_name] * quantity
            total_investment += investment

print("Total Portfolio Value:", total_investment)

file=open("portfolio.txt", "w")
file.write("STOCK PORTFOLIO TRACKER\n")
file.write("Available Stocks:\n")
for stock, price in stock_prices.items():   
    file.write(f"{stock}: {price}\n")   
file.write(f"Total Portfolio Value: {total_investment}\n")
file.close()
