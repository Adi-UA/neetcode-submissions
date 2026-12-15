class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp=[0]*len(text2)
        for i in range(len(text1)):
            row=[0]*len(text2)
            for j in range(len(text2)):
                if text2[j]==text1[i]:
                    row[j]=1+dp[j-1] if j-1>=0 else 1
                else:
                    row[j]=row[j-1] if j-1>=0 else 0
                    row[j]=max(row[j],dp[j])

            print(row)
            dp=row
        return dp[-1]
