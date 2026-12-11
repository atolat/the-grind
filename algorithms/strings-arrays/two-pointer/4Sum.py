class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        quadruplets = []
        def find_pairs(first: int, second: int):
            nonlocal quadruplets
            nonlocal target
            start, end = second + 1, len(nums) - 1
            while start < end:
                _sum = nums[first] + nums[second] + nums[start] + nums[end]
                if _sum == target:
                    quadruplets.append([nums[first], nums[second], nums[start], nums[end]])
                    start += 1
                    end -= 1
                    # Handle duplicates
                    while start < end and nums[start - 1] == nums[start]:
                        start += 1
                    while end > 0 and nums[end + 1] == nums[end]:
                        end -= 1
                else:
                    if _sum < target:
                        start += 1
                    else:
                        end -= 1
        n = len(nums)
        for i in range(len(nums)-3):
            # Min possible sum > target
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break
            # Max possible sum < targetgt
            if nums[i] + nums[n - 1] + nums[n - 2] + nums[n - 3] < target:
                continue
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i + 1, len(nums) - 2):
                if nums[i] + nums[j] + nums[j+1] + nums[j+2] > target:
                    break
                if nums[i] + nums[j] + nums[n-1] + nums[n-2] < target:
                    continue
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                find_pairs(i, j)
        return quadruplets
