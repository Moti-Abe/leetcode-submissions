class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        consistent_str = 0
        for word in words:
            for c in word:
                if c not in allowed:
                    consistent_str -= 1
                    break
            consistent_str += 1
        return consistent_str

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna