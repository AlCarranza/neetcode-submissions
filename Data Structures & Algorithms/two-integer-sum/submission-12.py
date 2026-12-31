class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        need = {}
        for i in range(len(nums)):
            res = target - nums[i]
            if nums[i] in need:
                return [need[nums[i]], i]
            
            need[res] = i
        
        return [-1,-1]
