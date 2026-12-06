"""
Understand:
Input: string s
Output: bool t / f -> t if palindrome f if not

Plan:
Initial Thoughts - run through the string, creating new string of reversed characters, then comparing to og string.
do we have to account for spaces?
we just want the characters, and to compare og & reversed strings
what im thinking of is definitely not the optimal solution
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while r > l and not s[r].isalnum():
                r -= 1

            if s[l].lower() != s[r].lower():
                return False
            l, r = l+1, r-1
            
        return True
