class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        
        for m in strs:
            key = tuple(sorted(m))  # ou "".join(sorted(m))
            seen[key].append(m)
        return list(seen.values()) 