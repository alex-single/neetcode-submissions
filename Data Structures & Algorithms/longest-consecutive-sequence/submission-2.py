class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)  == 0:
            return 0
        f = set(nums)
        sortNum = sorted(list(f))
        top = 1
        count = 1
        for i in range(len(sortNum) - 1):
            if (sortNum[i] + 1) != (sortNum[(i+1)]):
                count = 1
            else:
                count = count + 1
                top = max(top,count)

        return top

                

            
