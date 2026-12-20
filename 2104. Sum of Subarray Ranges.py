You are given an integer array nums. The range of a subarray of nums is the difference between the largest and smallest element in the subarray.
Return the sum of all subarray ranges of nums.
A subarray is a contiguous non-empty sequence of elements within an array.

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for sign in (1, -1):
            stack = []

            for i in range(n + 1):
                while stack and (i == n or sign * nums[stack[-1]] < sign * nums[i]):
                    j = stack.pop()
                    k = stack[-1] if stack else -1
                    ans += sign * nums[j] * (j - k) * (i - j)

                if i < n:
                    stack.append(i)

        return ans
