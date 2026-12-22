class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest = 0
        for i in range(len(accounts)):
            richest = max(richest, sum(accounts[i]))
            
            
        return richest


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna