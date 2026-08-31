class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l = 0
        r = len(numbers) - 1

        while(l < r):
            
            if numbers[r] + numbers[l] == target:
                lis = []
                lis.append(l+1)
                lis.append(r+1)
                return lis
            
            while(l < r):
                if numbers[r] + numbers[l] == target:
                    lis = []
                    lis.append(l+1)
                    lis.append(r+1)
                    return lis
                else:
                    r -= 1
            l += 1
            r = len(numbers) -1
