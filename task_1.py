import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict:
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount: int) -> dict:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    prev = [-1] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin

    result = {}
    cur = amount
    while cur > 0:
        coin = prev[cur]
        result[coin] = result.get(coin, 0) + 1
        cur -= coin

    # sorted in such way because of homework example
    return dict(sorted(result.items()))


amount = 113

greedy_time_sec = timeit.timeit(lambda: find_coins_greedy(amount), number=3)
dynamic_time_sec = timeit.timeit(lambda: find_min_coins(amount), number=3)

greedy_time_ms = (greedy_time_sec / 3) * 1000
dynamic_time_ms = (dynamic_time_sec / 3) * 1000

greedy_result = find_coins_greedy(amount)
dynamic_result = find_min_coins(amount)

print(f"Greedy result: {greedy_result}, "
      f"Avg time: {greedy_time_ms:.4f} ms")

print(f"Dynamic result: {dynamic_result}, "
      f"Avg time: {dynamic_time_ms:.4f} ms")
