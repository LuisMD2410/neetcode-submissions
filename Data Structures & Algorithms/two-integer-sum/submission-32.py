class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for idx, num in enumerate(nums):
            difference = target - num
            if difference in hashmap:
                return [hashmap[difference], idx]
            hashmap[num] = idx