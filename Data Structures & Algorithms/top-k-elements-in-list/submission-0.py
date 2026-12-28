class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        fre = Counter(nums)
        top = []
        v= sorted(fre.items(), key=lambda item: item[1], reverse=True)
        for i in range(k):
            top.append(v[i][0])
        return top
        