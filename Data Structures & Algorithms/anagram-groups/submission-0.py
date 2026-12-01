class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for m in strs:
            sorted_list = sorted(list(m))
            if str(sorted_list) in seen:
                seen[str(sorted_list)].append(m)
            else:
                seen[str(sorted_list)] = [m]
        return list(seen.values())

