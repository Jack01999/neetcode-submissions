class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = []
        dp.append(max(nums[0], 0))
        totalMax = nums[0]
        for i in range(1, len(nums)):
            currMax = max(dp[i-1]+nums[i], nums[i])
            totalMax = max(currMax, totalMax)
            dp.append(currMax)
        return totalMax

        