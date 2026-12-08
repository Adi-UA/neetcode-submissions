class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0]=='0':
            return 0
        prev=1
        curr=1
        for i in range(1,len(s)):
            tmp=curr
            # double
            if 10<=int(s[i-1:i+1])<=26:
                curr=prev
            else:
                curr=0
            # single
            if s[i]!='0':
                curr+=tmp
            
            prev=tmp
        return curr
            