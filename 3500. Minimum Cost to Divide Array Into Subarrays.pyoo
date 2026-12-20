You are given two integer arrays, nums and cost, of the same size, and an integer k.
You can divide nums into subarrays. The cost of the ith subarray consisting of elements nums[l..r] is:
(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r]).
Note that i represents the order of the subarray: 1 for the first subarray, 2 for the second, and so on.
Return the minimum total cost possible from any valid division.

from typing import List
from collections import deque
 
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        total = sum(cost)
        hull = deque([(0, 0)])
        s = c = dp = 0
 
        def value(line, x):
            return line[0] * x + line[1]
 
        for a, b in zip(nums, cost):
            s += a
            c += b
 
            while len(hull) > 1 and value(hull[0], s) >= value(hull[1], s):
                hull.popleft()
 
            dp = s * c + k * total + value(hull[0], s)
            line = (-c, dp - k * c)
 
            while len(hull) > 1:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]
                m3, b3 = line
 
                if (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2):
                    hull.pop()
                else:
                    break
 
            hull.append(line)
 
        return dp
