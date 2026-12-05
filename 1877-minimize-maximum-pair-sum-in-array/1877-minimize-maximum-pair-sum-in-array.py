class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        l, r = 0, n-1
        mx = 0
        while l < r:
            mx = max(mx, nums[l] + nums[r])
            l += 1
            r -= 1
            
            
        return mx

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna