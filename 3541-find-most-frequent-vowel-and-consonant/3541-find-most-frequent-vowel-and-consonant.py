class Solution:
    def maxFreqSum(self, s: str) -> int:
        vol = { 'a': 0, 'e':0, 'i':0, 'o':0, 'u':0 }
        con = {}
        for c in s:
            if c in vol:
                vol[c] += 1
            else:
                con[c] = con.get(c, 0) + 1
        
        vmax = 0
        for key, val in vol.items():
            vmax = max(vmax, val)
        cmax = 0
        for key, val in con.items():
            cmax = max(cmax, val)
        
        return cmax + vmax

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna