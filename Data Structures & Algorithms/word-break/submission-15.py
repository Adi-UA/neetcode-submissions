class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp=[False]*(len(s))
        for i in range(len(s)):
            target=s[:i+1]
            for w in wordDict:
                remainder=len(target)-len(w)
                if remainder<0:
                    continue
                if not remainder and w==target:
                    dp[i]=True
                if remainder>0 and dp[remainder-1]==True and w==target[remainder:]:
                    dp[i]=True
        return dp[-1]
                
