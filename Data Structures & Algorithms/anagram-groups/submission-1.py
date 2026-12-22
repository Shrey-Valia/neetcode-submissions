class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for i, n in enumerate(strs):
            key = "".join(sorted(n))
            if key in map:
                map[key].append(n)
            else:
                map[key] = [n]
        return(list(map.values()))