class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for idx, num in enumerate(nums):
            difference = target - num
            if hashmap.get(difference) == None:
                hashmap[num] = idx
            else:
                return [hashmap[difference], idx]