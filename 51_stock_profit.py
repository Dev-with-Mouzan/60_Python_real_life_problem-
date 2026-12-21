# Problem 51: Stock Profit
# Daily share prices are given. You can buy once and sell once later. Print the maximum profit possible (0 if none).
# Input [7, 1, 5, 3, 6, 4]
# Output 5

prices = [7, 1, 5, 3, 6, 4]

if not prices:
    print(0)
else:
    min_price = prices[0]
    max_profit = 0
    for price in prices[1:]:
        if price - min_price > max_profit:
            max_profit = price - min_price
        if price < min_price:
            min_price = price
    print(max_profit)