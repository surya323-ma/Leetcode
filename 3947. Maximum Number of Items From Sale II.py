You are given a 2D integer array items, where items[i] = [factori, pricei] represents the ith item. You are also given an integer budget.

There are unlimited copies of each item available for purchase. You may buy any number of copies of any items such that the total cost of the purchased copies is at most budget.

After buying items, you may receive free copies according to the following rules:

Each purchased copy of item i can give you at most one free copy of another item j.
The free item must satisfy i != j and factori divides factorj.
For each ordered pair (i, j), you can receive a free copy of item j from purchases of item i at most once, regardless of how many copies of item i you buy.
The same item j can be received multiple times for free if it is received from purchases of different item types.
Return the maximum total number of item copies you can obtain, including both purchased copies and free copies, while spending at most budget on purchased items.
                                                                                                              
from collections import Counter
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = Counter(f for f, _ in items)
        mx = max(freq)
        cnt = [0] * (mx + 1)
        for d in range(1, mx + 1):
            for m in range(d, mx + 1, d):
                cnt[d] += freq[m]
        mn = min(p for _, p in items)
        groups = sorted((p, cnt[f] - 1) for f, p in items)
        rem = budget
        pairs = 0
        for p, k in groups:
            if p >= 2 * mn:
                break
            t = min(k, rem // p)
            pairs += t
            rem -= t * p
        return pairs * 2 + rem // mn                                                                                                             
