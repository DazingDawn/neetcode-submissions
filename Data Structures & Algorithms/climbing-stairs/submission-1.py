class Solution:
    def climbStairs(self, n: int) -> int:

        # loop through all possibilities of using the sum of 1 or 2 till reached n
        cache = {}

        def recursive(num):
            if num in cache:
                return cache[num]

            if num == 0 or num == 1:
                cache[num] = 1
                return 1
            else:
                cache[num] = recursive(num-2) + recursive(num-1)
                return cache[num]

        return recursive(n)





        #2,3,5,8,13,21