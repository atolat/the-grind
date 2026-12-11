from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1 # Max num of allowed duplicates
        write = 0
        for read in range(len(nums)):
            while write < k or nums[write - k] != nums[read]:
                nums[write] = nums[read]
                write += 1
        return write
