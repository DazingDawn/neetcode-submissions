class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        nums = sorted(nums)

        def smallerProblem(skip, target):
            if skip >= len(nums):
                return []
            if nums[skip] > target:
                return []
            if nums[skip] == target:
                return [[nums[skip]]]
            
            withTake = smallerProblem(skip, target - nums[skip])
            withSkip = smallerProblem(skip + 1, target)
            withTakeFixed = []
            #print(withTake, withSkip)

            for solutionList in withTake:
                withTakeFixed.append([nums[skip]] + solutionList)

            return withTakeFixed + withSkip
        
        return smallerProblem(0, target)


