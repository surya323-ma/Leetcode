You are given a 2D integer array items, where items[i] = [factori, pricei] represents the ith item. You are also given an integer budget.

There are unlimited copies of each item available for purchase.You may buy any number of copies of any items such that the total cost of the purchased copies is at most budget.

After buying items, you may receive free copies according to the following rules:

For each item i that you bought at least one copy of, you receive one free copy of every item j such that j != i and factori divides factorj.
Buying multiple copies of the same item i does not give additional free copies through item i.
The same item j can be received multiple times for free if it is received from purchases of different item types.
Return the maximum total number of item copies you can obtain, including both purchased copies and free copies, while spending at most budget on purchased items.

from collections import Counter
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        freq = Counter(f for f, _ in items)
        mx = max(freq)
        cnt = [0] * (mx + 1)
        for d in range(1, mx + 1):
            for m in range(d, mx + 1, d):
                cnt[d] += freq[m]
        dp = [0] * (budget + 1)
        for f, c in items:
            b = cnt[f] - 1
            for x in range(budget, c - 1, -1):
                dp[x] = max(dp[x], dp[x - c] + b + 1)
            for x in range(c, budget + 1):
                dp[x] = max(dp[x], dp[x - c] + 1)
        return max(dp)
