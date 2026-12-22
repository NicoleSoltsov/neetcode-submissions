class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        new_dict = {}

        for x in strs: 
            key = "".join(sorted(x))
            if key in new_dict:
                new_dict[key].append(x)
            else:
                new_dict[key] = [x]
        return list(new_dict.values())