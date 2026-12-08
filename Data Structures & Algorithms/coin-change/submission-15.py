class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp=[-1]*(amount+1);dp[0]=0
        for t in range(1,amount+1):
            res=float("infinity")
            for c in coins:
                if t-c>=0 and dp[t-c]!=-1:
                    res=min(dp[t-c]+1,res)
            dp[t]=res if res!=float("infinity") else -1
        return dp[-1]