class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, x in enumerate(nums):
            complement = target - x
            if complement in nums:
                if nums.index(complement) != i:
                    return sorted([i, nums.index(complement)])
        
