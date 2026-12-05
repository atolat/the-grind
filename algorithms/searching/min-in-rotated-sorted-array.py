class Solution:
    def findMin(self, nums: list[int]) -> int:
        last = nums[-1]
        lo, hi = 0, len(nums) - 1
        # Find the first value <= the fixed last element.
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] <= last:
                hi = mid - 1
            else:
                lo = mid + 1
        return nums[lo]
