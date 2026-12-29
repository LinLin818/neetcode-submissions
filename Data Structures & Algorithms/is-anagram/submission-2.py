class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dictionary_s = {}
        dictionary_t = {}

        for i in s:
            if i not in dictionary_s:
                dictionary_s[i] = 1
            else:
                dictionary_s[i] += 1

        for j in t:
            if j not in dictionary_t:
                dictionary_t[j] = 1
            else:
                dictionary_t[j] += 1
        
        for e, v in dictionary_s.items():
            if e not in dictionary_t or dictionary_t[e] != v:
                return False
        return True


