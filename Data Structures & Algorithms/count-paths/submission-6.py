class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prev=[1]*n
        for i in range(m-2,-1,-1):
            for i in range(n-2,-1,-1):
                prev[i]+=prev[i+1]
        return prev[0]