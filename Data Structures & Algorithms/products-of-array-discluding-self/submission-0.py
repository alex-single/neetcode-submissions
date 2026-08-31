class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        out = []
        count = len(nums)
        
        for i in range(len(nums)):
            
            out.append(1) 
            for j in range(len(nums)):
                
                if i is not j:
                    out[i] = out[i] * nums[j]
                   
        return out