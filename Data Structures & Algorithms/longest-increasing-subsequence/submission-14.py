class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 1
        lis=[1]*len(nums)
        for i in range(1,len(nums)):
            longest=1
            for j in range(i):
                if nums[j]<nums[i]:
                    longest=max(longest,1+lis[j])
            lis[i]=longest
        print(lis)
        return max(lis)