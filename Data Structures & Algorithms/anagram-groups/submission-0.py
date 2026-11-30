class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=defaultdict(list)
        count=[0]*26
        for s in strs:
            count=[0]*26  # create a new count  everytime for each string
            for c in s:
                count[ord(c)-ord("a")]+=1
            #eat= count[ index 0: 1 index 4: 1 ...]
            result[tuple(count)].append(s)
            # key = count[ index 0: 1 index 4: 1 ...] :[eat, ate, tea]
        return list(result.values())



