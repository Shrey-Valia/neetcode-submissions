class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s = list(s)
        contains = set()
        record = 0
        l=0
        for r in range(len(s)):
            while s[r] in contains:
                contains.remove(s[l])
                l += 1
            contains.add(s[r])
            record = max(record, r-l+1)
        return record

        