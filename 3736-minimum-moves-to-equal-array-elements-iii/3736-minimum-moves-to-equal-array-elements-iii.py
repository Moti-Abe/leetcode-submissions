class Solution:
    def minMoves(self, nums: List[int]) -> int:
        mx = max(nums)
        min_moves = 0 
        for num in nums:
            min_moves += (mx-num)
        return min_moves


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna