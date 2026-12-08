class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        out = [-1 for _ in range(len(nums))]
        i = 0
        j = len(nums) - 1
        idx = len(nums) - 1
        while i <= j:
            i_sq, j_sq = nums[i] ** 2, nums[j] ** 2
            if i_sq > j_sq:
                out[idx] = i_sq
                idx -= 1
                i += 1
            else:
                out[idx] = j_sq
                j -= 1
                idx -= 1
        return out
