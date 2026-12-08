from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Use two pointers since the input array is sorted
        start, end = 0, len(numbers) - 1
        while start <= end:
            _sum = numbers[start] + numbers[end]
            if _sum == target:
                return [start + 1, end + 1]
            else:
                if _sum < target:
                    start += 1
                else:
                    end -= 1
        return [-1, -1]
