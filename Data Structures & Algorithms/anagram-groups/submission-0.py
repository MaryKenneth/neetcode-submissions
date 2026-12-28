class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        maps = {}
        for word in strs:
            s_word = "".join(sorted(word))
            if s_word not in maps:
                maps[s_word] = [word]
            else:
                maps[s_word].append(word)
        return [maps[s] for s in maps]


        