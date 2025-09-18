def task3(prices: list[int]) -> int:
    min_price = 10**4+1
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        else:
            max_profit = max(max_profit, price - min_price)

    return max_profit


