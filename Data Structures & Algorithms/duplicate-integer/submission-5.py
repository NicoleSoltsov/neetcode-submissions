class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = Counter(nums)
        for x in dict.values():
            if x >=2:
                return True
        return False
            