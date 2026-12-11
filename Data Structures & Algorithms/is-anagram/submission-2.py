class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ch_s = {}
        ch_t = {}

        for ch in s:
            if ch not in ch_s:
                ch_s[ch] = 1
            else:
                ch_s[ch] += 1
        
        for ch in t:
            if ch not in ch_t:
                ch_t[ch] = 1
            else:
                ch_t[ch] += 1
        
        return ch_s == ch_t