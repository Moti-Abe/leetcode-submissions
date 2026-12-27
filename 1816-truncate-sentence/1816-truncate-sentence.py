class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        s = s.split(" ")
        res = []
        for i in range(k):
            res.append(s[i])
            
        return " ".join(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna