You are given an integer array nums.

A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.

You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.Return an integer denoting the maximum length of the arithmetic subarray you can select.
from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        L, R = [2] * n, [2] * n

        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1

        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1

        ans = max(L)

        for i in range(1, n-1):
            ans = max(ans, L[i-1]+1, R[i+1]+1)
            d, rem = divmod(nums[i+1]-nums[i-1], 2)

            if rem == 0:
                l = L[i-1] if i > 1 and nums[i-1]-nums[i-2] == d else 1
                r = R[i+1] if i+2 < n and nums[i+2]-nums[i+1] == d else 1
                ans = max(ans, l+r+1)

        return min(n, max(ans, R[1]+1, L[-2]+1))
