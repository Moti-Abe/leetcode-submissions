class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        mat = []
        mp = {}

        for num in nums:
            mp[num] = mp.get(num, 0) + 1

            if mp[num] > len(mat):
                mat.append([])

            mat[mp[num] - 1].append(num)

        return mat