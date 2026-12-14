from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        min_height = float('inf')
        max_area = 0
        start, end = 0, len(height) - 1
        while start < end:
            min_height = min(height[start], height[end])
            max_area = max(max_area, min_height * (end - start))
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1
        return max_area
