class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(len(s)):
            if s[i] == s[n-1-i]:
                return i
                
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna