class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        def recursion(start):
            if start == len(nums):
                return [tuple()]
            
            exclude = list(recursion(start + 1))
            include = [i + (nums[start],) for i in exclude]

            return set(exclude + include)

        return list(recursion(0))