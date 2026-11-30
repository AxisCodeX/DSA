
#maintainnig a running minimum/maximum
def stock(arr):
    cheap_price = arr[0]
    max_profit = 0

    for today_price in arr:
        cheap_price = min(cheap_price , today_price)
        profit = today_price - cheap_price
        max_profit = max(profit,max_profit)
    return max_profit

prices = [7,2,1,5,6,4,8]
t = stock(prices)
print(t)
