class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res={}
        for word in strs:
            s="".join(sorted(word))
            if s not in res:
                res[s]=[word]            
            else:
                res[s].append(word)
        return list(res.values())