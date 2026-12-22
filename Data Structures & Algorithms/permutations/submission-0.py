class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        def backtrack(restNums: List[int]):
            if len(restNums) <= 1:
                return [restNums]
            else:
                results = []
                for i, num in enumerate(restNums):
                    back = restNums[i+1:]
                    front = restNums[:i]
                    rest = front + back
                    results += [[num] + i for i in backtrack(rest)]
            
            return results
        
        return backtrack(nums)