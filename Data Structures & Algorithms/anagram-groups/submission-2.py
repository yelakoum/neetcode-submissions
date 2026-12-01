class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #seen = {}
        #for m in strs:
            #sorted_list = sorted(list(m))
            #key = str(sorted_list)
           # if key in seen:
            #    seen[key].append(m)
          #  else:
         #       seen[key] = [m]
        #return list(seen.values())
        seen = defaultdict(list)
        for m in strs:
            count = [0] * 26
            for c in m:
                count[ord(c) - ord('a')] += 1
            seen[tuple(count)].append(m)
        return list(seen.values())

