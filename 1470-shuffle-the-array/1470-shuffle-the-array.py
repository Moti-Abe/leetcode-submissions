class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l, r = 0, len(nums)//2
        res = []
        while l < len(nums)//2:
            res.append(nums[l])
            res.append(nums[r])
            l += 1
            r += 1
        return res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna