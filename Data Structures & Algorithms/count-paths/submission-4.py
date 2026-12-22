class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        cache = {}
        def recursive(i, j):
            #result = cache[(i,j)]
            if (i,j) in cache:
                return cache[(i,j)]
            if i == m-1 and j == n-1:
                result = 1
            elif i >= m:
                result = 0
            elif j >= n:
                result = 0
            else:
                result = recursive(i, j+1) + recursive(i+1, j)

            cache[(i,j)] = result
            return result

        return recursive(0,0)
