class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right_product = []
        left_product = []
        product = 1
        for i in nums:
            right_product.append(product)
            product = product*i
        product = 1
        for i in range(len(nums)-1, -1, -1):
            left_product.append(product)
            product = product*nums[i]
        ans = []
        for i in range(len(nums)):
            ans.append(right_product[i]*left_product[len(nums)-i-1])

        return ans



        