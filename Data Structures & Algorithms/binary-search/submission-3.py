class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def recursive(start, end):
            mid = (end + start) // 2
            if end == start:
                return -1
            if target < nums[mid]:
                end = mid
            elif target > nums[mid]:
                start = mid + 1
            elif target == nums[mid]:
                return mid

            return recursive(start, end)


        return recursive(0, len(nums))



