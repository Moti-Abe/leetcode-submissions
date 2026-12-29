class Solution:
    def sortSentence(self, s: str) -> str:
        s = s.split(" ")
        res = [""]*len(s)
        for st in s:
            i = int(st[-1])
            res[i-1] = st[:len(st)-1]
        
        
        return " ".join(res)
