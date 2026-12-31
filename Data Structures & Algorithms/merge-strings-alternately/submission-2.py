class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
       s_len = min(len(word1), len(word2)) 
       merge= []
       i = 0
       while i < s_len:
        merge.append(word1[i])
        merge.append(word2[i])
        i += 1
       merge.append(word1[i:])
       merge.append(word2[i:])
       return "".join(merge)
    
