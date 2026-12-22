class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalMulti = 1
        zeroLoc = -1
        output = []

        for i, num in enumerate(nums):
            if num == 0:
                if zeroLoc != -1:
                    return [0] * len(nums)
                zeroLoc = i
            else:
                totalMulti = totalMulti * num
        
        if zeroLoc == -1:
            for num in nums:
                output.append(totalMulti//num)
            return output

        for i, num in enumerate(nums):
            if i != zeroLoc:
                output.append(0)
            else:
                output.append(totalMulti)
        
        return output
        

