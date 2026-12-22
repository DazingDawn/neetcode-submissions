class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        def num_key(n):
            return count[n]

        return sorted(count.keys(), key = num_key) [-k:]
