class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for num in nums:
            if num in freqs:
                freqs[num] += 1
            else:
                freqs[num] = 1
        counts = []
        for key,value in freqs.items():
            counts.append([value, key])
        
        counts.sort()
        counts.reverse()
        results = []
        for i in range(0, k):
            results.append(counts[i][1])

        return results