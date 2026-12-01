class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for m in strs:
            sorted_list = sorted(list(m))
            key = str(sorted_list)
            if key in seen:
                seen[key].append(m)
            else:
                seen[key] = [m]
        return list(seen.values())

