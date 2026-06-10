portfolio = {}

n = int(input("How many stocks? "))

for _ in range(n):
    stock = input("Stock Name: ")
    qty = int(input("Quantity: "))
    price = float(input("Price per Share: "))
    portfolio[stock] = qty * price

print("\nPortfolio:")
total = 0

for stock, value in portfolio.items():
    print(f"{stock}: ₹{value}")
    total += value

print("Total Portfolio Value: ₹", total)