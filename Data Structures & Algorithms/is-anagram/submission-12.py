class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        bank = {}
        if len(s) != len(t):
            return False
            
        for i in s:
            if i in bank:
                bank[i] += 1
            else:
                bank[i] = 1
        for j in t:
            if j not in bank:
                return False
            else:
                bank[j] -=1
                if bank[j] < 0:
                    return False
        
        return True
