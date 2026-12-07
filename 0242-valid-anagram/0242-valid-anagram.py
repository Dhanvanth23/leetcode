class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        res={}
        for i in range(len(s)):
            res[s[i]]=res.get(s[i],0)+1
        res1={}
        for i in range(len(t)):
            res1[t[i]]=res1.get(t[i],0)+1
        return res==res1
        
        
        
        