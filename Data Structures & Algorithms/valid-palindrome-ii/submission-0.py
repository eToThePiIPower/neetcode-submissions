class Solution:
    def validPalindrome(self, s: str) -> bool:
        start, end = 0, len(s) - 1
        skips = 0

        def isPalindrome(left: int, right: int) -> bool:
            nonlocal skips
            while left < right:
                if s[left] != s[right] and skips >= 1:
                    return False
                if s[left] != s[right]:
                    skips += 1
                    return isPalindrome(left+1, right) or isPalindrome(left, right - 1)
                left, right = left + 1, right - 1
            return True
        
        return isPalindrome(start, end)