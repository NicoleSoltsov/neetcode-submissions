class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        new_list = []
        for x in range(k):
            new_max = max(counts, key = counts.get)
            new_list.append(new_max)
            del counts[new_max]
        return new_list