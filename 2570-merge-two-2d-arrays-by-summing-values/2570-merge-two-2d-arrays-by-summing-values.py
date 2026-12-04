class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        mp = {}
        n = len(nums1)
        m = len(nums2)
        output = []
        l, r = 0, 0
        while l < n and r < m:
            if nums1[l][0] < nums2[r][0]:
                mp[nums1[l][0]] = mp.get(nums1[l][0], 0) + nums1[l][1]
                l +=1   
            else:
                mp[nums2[r][0]] = mp.get(nums2[r][0], 0) + nums2[r][1]
                r += 1
        
        while l < n:
            mp[nums1[l][0]] = mp.get(nums1[l][0], 0) + nums1[l][1]
            l +=1
        while r < m:
            mp[nums2[r][0]] = mp.get(nums2[r][0], 0) + nums2[r][1]
            r += 1  
        
        
        for key, val in mp.items():
            output.append([key,val])
      
        return output
        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna