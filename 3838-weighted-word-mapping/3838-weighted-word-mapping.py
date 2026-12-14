class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        mp = {i: char for i, char in enumerate(reversed(string.ascii_lowercase))}
        
        s = ""
        for word in words:
            word_sum = 0
            for c in word:
                word_sum += weights[ord(c) - ord('a')]
                
            s += mp[word_sum%26]
            
            
        return s

        



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna