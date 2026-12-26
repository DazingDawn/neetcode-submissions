class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        bank = defaultdict(int)

        for index, value in enumerate(nums):

            if target - value in bank:
                return [bank[target - value], index]
            
            bank[value] = index