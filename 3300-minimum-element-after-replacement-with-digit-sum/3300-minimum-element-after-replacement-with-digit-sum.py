class Solution:
    def minElement(self, nums: List[int]) -> int:
        arr = []
        for num in nums:
            s = str(num)
            s = list(s)
            total = 0
            for i in s:
                total += int(i)
            arr.append(total)
        
        return min(arr)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna