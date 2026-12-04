class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:  

        n = len(nums)
        res = [1] * n

        # res[i] = produit de tout ce qui est à GAUCHE de i
        left = 1
        for i in range(n):
            res[i] = left
            left *= nums[i]

        # on multiplie par le produit de tout ce qui est à DROITE de i
        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right *= nums[i]

        return res
        