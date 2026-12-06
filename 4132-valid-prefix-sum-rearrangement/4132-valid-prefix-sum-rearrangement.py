class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        if sum(nums) == k:
            return []

        nums.sort()

        if nums[0] > k:
            return nums
        
        #1,2,3,3
        prefix = 0 
        i = 0 
        for i in range(len(nums)):
            prefix += nums[i] 
            if prefix == k : 
                if nums[i] != nums[-1]:
                    nums[i],nums[-1] = nums[-1],nums[i]
                elif nums[0] != nums[-1]:
                    nums[0],nums[-1] = nums[-1],nums[0]
                else:
                    return []
                break
                    
        return nums
