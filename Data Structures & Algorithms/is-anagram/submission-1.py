class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        if len(s) != len(t):
            return False
        if not s and not t:
            return True
        s_dict = Counter(s)
        for i in t:
            if i not in s_dict:
                return False
            elif i in s_dict and s_dict[i] > 0:
                s_dict[i] -= 1
            else:
                return False
        return True
            



        