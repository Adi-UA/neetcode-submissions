class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=nums[0]
        if len(nums)==1:
            return res
        # forward
        mn,mx=nums[0],nums[0]
        for n in nums[1:]:
            tmp=mn
            mn=min(n,mn*n,mx*n)
            mx=max(n,tmp*n,mx*n)
            res=max(mx,res)
        mn,mx=nums[-1],nums[-1]
        for n in nums[-2::-1]:
            tmp=mn
            mn=min(n,mn*n,mx*n)
            mx=max(n,tmp*n,mx*n)
            res=max(mx,res)
        return res