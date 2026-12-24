class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        maxLength = 0
        window = set()
        for r in range(len(s)):
            if s[r] not in window:
                window.add(s[r])
                maxLength = max(maxLength, r - l + 1)
            else:
                while s[r] in window:
                    window.remove(s[l])
                    l += 1
                window.add(s[r])
        return maxLength