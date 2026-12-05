class Solution:
    def countSubstrings(self, s: str) -> int:
        def helper(s):
            t='#'+'#'.join(s)+'#'
            counts=[0]*len(t)
            l,r=0,0
            for i in range(len(t)):
                counts[i]=min(counts[l+r-i],r-i) if r-i>0 else 0
                while i+counts[i]+1<len(t) and i-counts[i]-1>=0 and t[i+counts[i]+1]==t[i-counts[i]-1]:
                    counts[i]+=1   
                if i+counts[i]>r:
                    l,r=i-counts[i],i+counts[i]
            return counts
        counts=helper(s)
        res=0
        for c in counts:
            res+=(c+1)//2
        return res