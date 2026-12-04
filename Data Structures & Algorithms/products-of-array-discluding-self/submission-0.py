class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:  

        zeros = nums.count(0)
        prod = 1
        for p in nums:
            if p != 0:
                prod *= p
        if zeros > 1:
            return [0] * len(nums)
        if zeros == 1:
            return [prod if p == 0 else 0 for p in nums]
        return [prod // p for p in nums]
        