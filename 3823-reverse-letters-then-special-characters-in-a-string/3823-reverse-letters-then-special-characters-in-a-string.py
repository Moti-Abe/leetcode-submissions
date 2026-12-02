class Solution:
    def reverseByType(self, s: str) -> str:
        n = len(s)
        s = list(s)
        l, r = 0, n-1

        while l < r:
            
            if not s[l].isalpha():
                l += 1
            if not s[r].isalpha():
                r -= 1
            if s[l].isalpha() and s[r].isalpha():
                s[l], s[r] = s[r], s[l]
                l +=1
                r -=1

        l, r = 0, n-1   
        while l < r:
            
            if s[l].isalpha():
                l += 1
            if s[r].isalpha():
                r -= 1
            if not s[l].isalpha() and not s[r].isalpha():
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
        
        return "".join(s)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna