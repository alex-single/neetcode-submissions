class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        word = ''
        for i in s:
            
            if i.isalnum():
                word += i.lower()
                print(i)
        reverseword = word[::-1]
        if word  == reverseword:
            return True
        else:
            return False
                
