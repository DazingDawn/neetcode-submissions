class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {}
        for w in strs:
            key = str(sorted(w))
            if key in dictionary:
                dictionary[key].append(w)
            else:
                dictionary[key] = [w]
                
        return list(dictionary.values())
            
