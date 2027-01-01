class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        n = len(A)
        ans = []
        seen = set()
        count = 0

        for i in range(n):
            if A[i] in seen:
                count += 1
            else:
                seen.add(A[i])

            if B[i] in seen:
                count += 1
            else:
                seen.add(B[i])

            ans.append(count)

        return ans