class Solution:
    def convertDateToBinary(self, date: str) -> str:
        arr = date.split("-")
        res = []
       
        for i in range(len(arr)):
            binary_str = f"{int(arr[i]):b}"
            res.append(binary_str)
            
        return "-".join(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna