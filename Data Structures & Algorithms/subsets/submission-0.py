class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #include and exclude
        # case 1: empty nums -> []
        # case 2: two different nums - > [num1, num2]

        def recursion(start):
            if start == len(nums):
                return [[]]

            exclude = recursion(start + 1)
            include = [i + [nums[start]] for i in exclude]
            
            return exclude + include
        
        return recursion(0)