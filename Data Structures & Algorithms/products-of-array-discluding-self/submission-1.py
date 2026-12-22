class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix(multiply or add from the front) and suffix(multiply or add from end) algorithm
        prefix = []
        runningProduct = 1
        suffix = []
        for i in nums:
            prefix.append(runningProduct)
            runningProduct = i * runningProduct
        runningProduct = 1
        for i in reversed(nums):
            suffix.append(runningProduct)
            runningProduct = i * runningProduct
        
        suffix = suffix[::-1]

        output = []

        for i in range(len(prefix)):
            output.append(prefix[i]*suffix[i])
        
        return output





