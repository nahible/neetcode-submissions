class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum(): #checks its still less than r, and if not alphanum, skip the junk till its alphanum to compare to alphanum of r
                l += 1
            while r > l and not s[r].isalnum(): #samething, checks if still greater than l, and skips junk until alphanum to compare w l
                r -= 1
            
            if s[l].lower() != s[r].lower(): #if the lowercase alphanums of l & r dont match auto return false
                return False

            l, r = l+1, r-1 #now move inwards
        return True #when it reaches middle and they all =