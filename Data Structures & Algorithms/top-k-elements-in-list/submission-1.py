class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(list)
        for n in nums:
            freq[n].append(n)

     
        return sorted(freq, key=lambda n: len(freq[n]), reverse=True)[:k]