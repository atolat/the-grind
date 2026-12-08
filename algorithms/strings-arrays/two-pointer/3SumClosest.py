from typing import List

class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        min_diff = float('inf')
        nums.sort()
        result = -1
        def find_pairs(first, target):
            nonlocal min_diff
            nonlocal result
            start, end = first + 1, len(nums) - 1
            while start < end:
                _sum = nums[first] + nums[start] + nums[end]
                if abs(target - _sum) < min_diff:
                    min_diff = abs(target - _sum)
                    result = _sum
                if _sum == target:
                    start += 1
                    end -= 1
                else:
                    if _sum < target:
                        start += 1
                    else:
                        end -= 1
        for i in range(len(nums)):
            find_pairs(i, target)
        return result
