class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        prefix=[1]*n
        product=1
        for i in range(len(nums)):
            prefix[i]=product
            product*=nums[i]
        postfix=[1]*n 
        product=1 
        for i in range(len(nums)-1,-1,-1):
            postfix[i]=product
            product*=nums[i]
        res=[]    
        for i in range(len(nums)):
            res.append(postfix[i]*prefix[i])
        return res    
