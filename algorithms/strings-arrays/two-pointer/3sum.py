class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        out = []
        def find_pairs(first, target):
            start, end = first + 1, len(nums) - 1
            while start < end:
                _sum = nums[first] + nums[start] + nums[end]
                if _sum == target:
                    out.append([nums[first], nums[start], nums[end]])
                    start += 1
                    end -= 1
                    # Skip duplicates
                    while start < end and nums[start - 1] == nums[start]:
                        start += 1
                    while end >= 0 and nums[end + 1] == nums[end]:
                        end -= 1
                else:
                    if _sum < target:
                        start += 1
                    else:
                        end -= 1
            
        if not nums or len(nums) < 3:
            return []
        for i in range(len(nums)):
            # Break early
            if nums[i] > 0: # First number is greater than 0, so subsequent numbers cannot form a triplet to add up to 0 since the array is sorted
                break
            if i > 0 and nums[i - 1] == nums[i]:
                continue
            find_pairs(i, 0)
        return out

            