class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = {}
        for c in s:
            mp[c] = mp.get(c,0) + 1
        sorted_mp = dict(sorted(mp.items(), key=lambda item: item[1]))
        if len(mp) <= k:
            return 0
        
        remove = len(mp)-k
        count = 0
        output = 0
        for key, val in sorted_mp.items():
            output += mp[key]
            count += 1
            if count == remove:
                break
        return output






# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna