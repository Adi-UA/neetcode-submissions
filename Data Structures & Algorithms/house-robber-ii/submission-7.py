class Solution:
    def rob(self, nums: List[int]) -> int:
        def maxRob(nums):
            print(nums)
            lrob,rrob=0,0
            for n in nums:
                tmp=rrob
                rrob=max(lrob+n,rrob)
                lrob=tmp
            return rrob
        length=len(nums)
        if length==1:
            return nums[0]
        return max(maxRob(nums[1:]),maxRob(nums[:length-1]))