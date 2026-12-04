class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # Lower bound: first index with value >= target.
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1

        if lo == len(nums) or nums[lo] != target:
            return [-1, -1]
        first = lo

        # Upper bound: first index with value > target; hi ends one before it.
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] <= target:
                lo = mid + 1
            else:
                hi = mid - 1

        return [first, hi]
