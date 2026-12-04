class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        mp = {}
        n = len(nums1)
        m = len(nums2)
        output = []
        for id, val in nums1:
            mp[id] = mp.get(id, 0) + val
        
        for id, val in nums2:
            mp[id] = mp.get(id, 0) + val
        
        for key, val in mp.items():
            output.append([key,val])
        output.sort(key=lambda x: x[0])
        return output
        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna