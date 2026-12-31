
app_name = "KAI Trader"

capital = 1000
buy_price = 100
sell_price = 110
quantity = 2

investment = buy_price * quantity
revenue = sell_price * quantity
profit = revenue - investment
balance = capital + profit

print("Welcome to", app_name)
print("Initial capital:", capital)
print("Investment:", investment)
print("Profit:", profit)
print("Updated balance:", balance)
