class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prev=[1]*n
        for r in range(m-2,-1,-1):
            row=[1]*n
            for i in range(n-2,-1,-1):
                row[i]=row[i+1]+prev[i]
            prev=row
        return prev[0]