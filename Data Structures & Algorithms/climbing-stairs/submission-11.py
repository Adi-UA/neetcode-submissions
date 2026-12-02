class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n
        prev=2
        prevprev=1
        for _ in range(3,n+1):
            tmp=prev
            prev=prev+prevprev
            prevprev=tmp
        return prev

