class Solution:
    def firstUniqChar(self, s: str) -> int:
        res={}
        for i in range(len(s)):
            res[s[i]]=res.get(s[i],0)+1
        for j in range(len(s)):
            if res[s[j]]==1:
                return j
        return -1