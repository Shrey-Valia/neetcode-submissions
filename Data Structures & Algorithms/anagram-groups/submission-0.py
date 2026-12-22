class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for i, n in enumerate(strs):
            if "".join(sorted(n)) in map:
                map["".join(sorted(n))].append(n)
            else:
                map["".join(sorted(n))] = [n]
        return(list(map.values()))