class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        res={}
        for i in arr:
            res[i]=res.get(i,0)+1
        values=res.values()
        return len(values)==len(set(values))