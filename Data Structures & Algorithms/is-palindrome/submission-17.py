class Solution:
    def isPalindrome(self, s: str) -> bool:
        # loop through the list and loop backwards
        s = s.lower()
        new = ""
        for c in s:
            if c.isalnum() == True:
                new += c

        for i in range(len(new)):
            if (new[i] != new[len(new) - 1 - i]):
                return False
        return True