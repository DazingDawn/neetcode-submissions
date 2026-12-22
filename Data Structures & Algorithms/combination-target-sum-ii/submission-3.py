class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        cache = {}
        # we take one number and we either skip it, or we include it and target minus that number cuz we including that guy
        # 
        candidates.sort()
        def dfs(skip, target):
            if (skip, target) in cache:
                return cache[skip, target]

            if skip >= len(candidates) and target == 0:
                return [tuple()]
            elif skip >= len(candidates) and target != 0:
                return []
            elif target < 0:
                return []
            
            include = dfs(skip + 1, target - candidates[skip])
            exclude = dfs(skip + 1, target) 

            liftedInclude = []

            for i in include:
                liftedInclude.append(i+(candidates[skip],))
                # cast individual elements as tuple with (variable,)
            output = set(liftedInclude + exclude)

            output = list(output)

            cache[skip, target] = output

            return output

        beforeList = dfs(0, target)

        return [list(i) for i in beforeList]