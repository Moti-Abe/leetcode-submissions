class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l, r = 0, 0
        res = []
        n, m = len(word1), len(word2)
        while l < n and r < m:
            res.append(word1[l])
            res.append(word2[r])
            l += 1
            r += 1
        
        while l < n:
            res.append(word1[l])
            l += 1
        
        while r < m:
            res.append(word2[r])
            r += 1
        
        return "".join(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna