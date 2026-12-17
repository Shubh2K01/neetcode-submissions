class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_map = {}

        for i, n in enumerate(nums):
            if target - n in diff_map:
                return [diff_map[target - n], i]
            diff_map[n] = i