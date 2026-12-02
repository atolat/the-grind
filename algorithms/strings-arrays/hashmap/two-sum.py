class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Without sorting
        # Optimal
        hmap = {}
        for i in range(len(nums)):
            compl = target - nums[i]
            if compl in hmap:
                return [i, hmap[compl]]
            hmap[nums[i]] = i
        
        
        