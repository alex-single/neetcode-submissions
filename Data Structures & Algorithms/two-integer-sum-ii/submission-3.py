class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = []
        l,r = 0, len(numbers) -1

        for i in numbers:
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]
            elif numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            
            

         
            
            