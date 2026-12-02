import json
#sample json data ( aage chal kar iski jagah live API data aa skta hai
crypto_json = """
{
    "coin": "BTC",
    "current_price": 89000,
    "buy_price": 90000,
    "sell_price": 100000
}
"""
# json string ko python dictionary me convert krna
data = json.loads(crypto_json)

coin = data["coin"]
current_price = float(data["current_price"])
buy_price = float(data["buy_price"])
sell_price = float(data["sell_price"])

#user se current price input lena
current_price = float(input(f"Enter the current price of {coin}:"))


#Signal decide 
if current_price <= buy_price:
    signal = "Buy"
elif current_price >= sell_price:
    signal = "Sell"
else:
    signal = "Hold"


#Clean output print krna
print("\n--- Crypto signal Report---")
print("Coin:", coin)
print("Current Price:", current_price)
print("Buy Price:", buy_price)
print("Sell Price:", sell_price)
print("Signal:", signal)
