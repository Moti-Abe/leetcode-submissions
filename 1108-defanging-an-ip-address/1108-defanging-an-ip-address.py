class Solution:
    def defangIPaddr(self, address: str) -> str:
        res = []
        for i in range (len(address)):
            if address[i] == ".":
                res.append("[")
                res.append(address[i])
                res.append("]")
                continue
            res.append(address[i])
        
        return "".join(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna