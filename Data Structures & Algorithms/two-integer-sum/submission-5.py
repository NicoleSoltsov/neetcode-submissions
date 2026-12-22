class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_dict = {}
        for i, x in enumerate(nums):
            complement = target - x
            if complement in new_dict:
                return [new_dict[complement], i]
            else:
                new_dict[x] = i