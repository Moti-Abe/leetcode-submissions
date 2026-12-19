class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        res = 0
        for i in range(len(nums)):
            if i%2 == 0:
                res += nums[i]
            else:
                res -= nums[i]
        
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna