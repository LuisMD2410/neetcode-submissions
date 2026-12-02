class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = [0] * 26
        seen_t = [0] * 26

        for char in s:
            seen_s[ord(char) - ord('a')] += 1
        
        for char in t:
            seen_t[ord(char) - ord('a')] += 1

        return seen_s == seen_t