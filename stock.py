stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total = 0

print("Available Stocks:")
for stock, price in stocks.items():
    print(stock, "=", price)

n = int(input("\nEnter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        amount = stocks[name] * qty
        total += amount
    else:
        print("Invalid Stock Name")

print("\nTotal Investment Value =", total)

with open("portfolio.txt", "w") as file:
    file.write("Total Investment Value = " + str(total))

print("Data saved to portfolio.txt")