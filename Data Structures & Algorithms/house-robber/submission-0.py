class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        def recursive(end):
            if end in cache:
                return cache[end]
            if end <= 0:
                cache[end] = 0
                return cache[end]
            else:
                cache[end] = max(recursive(end - 1), recursive(end - 2) + nums[end - 1])
                return cache[end]
        
        return recursive(len(nums))
