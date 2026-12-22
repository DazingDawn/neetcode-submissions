class Solution:
    def hammingWeight(self, n: int) -> int:
        print(n)
        counter = 0
        while n != 0:
            if n % 2 == 1:
                counter += 1
            n = n//2
        
        return counter