class Solution:
    def rob(self, nums: List[int]) -> int:
        lrob,rrob=0,0
        for i in range(len(nums)):
            tmp=rrob
            rrob=max(lrob+nums[i],rrob)
            lrob=tmp
        return rrob
