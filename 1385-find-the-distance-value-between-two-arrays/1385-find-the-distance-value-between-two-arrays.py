class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        count = 0
        for num1 in arr1:
            l, r = 0, len(arr2)
            
            while l < r:
                mid = (l+r)//2
                if (num1 - arr2[mid]) > d:
                    l = mid + 1
                else:
                    r = mid

            if l == len(arr2) or arr2[l] > num1 + d:
                count += 1
        
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna