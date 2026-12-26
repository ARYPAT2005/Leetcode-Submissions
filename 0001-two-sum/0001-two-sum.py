from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        maps = defaultdict(int)
        for right in range(len(nums)):
            if target - nums[right] in maps:
                return [maps[target - nums[right]], right]
            maps[nums[right]] = right
        