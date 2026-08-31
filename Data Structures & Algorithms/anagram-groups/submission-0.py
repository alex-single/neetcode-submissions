class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anas = defaultdict(list)
        for s in strs:
            key = tuple(sorted(s))
            anas[key].append(s)
        return list(anas.values())
