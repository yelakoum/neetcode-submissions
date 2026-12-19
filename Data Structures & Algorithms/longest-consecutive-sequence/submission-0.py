class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            if not nums:
                return 0

            sorted_list = sorted(set(nums))
            res = {}
            longest = 0

            for a in sorted_list:
                if (a - 1) not in res:
                    # Save current streak length BEFORE adding the new `a`
                    longest = max(longest, len(res))
                    res = {}
                res[a] = a

            return max(longest, len(res))
            