class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 3 zones
        # low, middle, high
        # Keep a pointer to track low and high bounds
        # low starts from 0, high from end of array
        # Use a pointer to iterate over every number
        scan = 0
        low, high = -1, len(nums)
        middle = 1 # pivot element - middle zone
        while scan < high:
            if nums[scan] < middle:
                low += 1
                nums[low], nums[scan] = nums[scan], nums[low]
                scan += 1
            else:
                if nums[scan] > middle:
                    high -= 1
                    nums[high], nums[scan] = nums[scan], nums[high]
                else: # Mid zone
                    scan += 1
