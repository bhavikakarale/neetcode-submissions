class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res =  defaultdict(list) # map character count to list of anagrams
        for s in strs: # iterate through strs
            count = [0] * 26 # for a to z letters

            for char in s:
                count[ord(char) - ord("a")] += 1 # use ascii values
            res[tuple(count)].append(s)
        return res.values()

