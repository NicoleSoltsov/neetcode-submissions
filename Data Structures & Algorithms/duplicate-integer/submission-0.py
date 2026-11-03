class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for x in Counter(nums).values():
            if x >= 2:
                return True
        return False