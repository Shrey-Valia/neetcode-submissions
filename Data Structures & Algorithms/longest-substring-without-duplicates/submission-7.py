class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l, r = 0, 0
        max_count = 0
        while r < len(s):
            if s[r] not in window:
                window.add(s[r])        
                r += 1
                max_count = max(max_count, r - l)
            else:
                window.remove(s[l])     
                l += 1
        return max_count