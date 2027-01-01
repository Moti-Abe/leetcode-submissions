class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)

        # 1. Find the first decreasing element from the right
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        # 2. Find the next greater element from the right
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1

            # 3. Swap them
            nums[i], nums[j] = nums[j], nums[i]

        # 4. Reverse the suffix
        nums[i + 1:] = reversed(nums[i + 1:])