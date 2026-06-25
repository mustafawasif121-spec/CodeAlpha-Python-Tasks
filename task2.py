
stock={
    "AAPL":180,
    "TSLA":250
}

stock_name=input("enter the stock name:")
quantity=int(input("enter the quantity:"))
price=stock[stock_name]
price= price * quantity
print("investment is",price)
