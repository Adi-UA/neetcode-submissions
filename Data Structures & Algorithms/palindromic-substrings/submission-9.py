class Solution:
    def countSubstrings(self, s: str) -> int:
        def helper(s):
            t='#'+'#'.join(s)+'#'
            counts=[0]*len(t)
            l,r=0,0
            for i in range(1,len(t)-1):
                counts[i]=min(counts[l+r-i],counts[i]+(r-i)//2) if r-i>0 else 0
                
                # expand 
                if t[i]=="#":
                    diff=1
                else:
                    diff=0
                step=2*(counts[i])+diff
                # print(f"i:{i}",[i-step,i+step],f"len:{len(t)}")
                while i+step<len(t) and i-step>=0 and t[i+step]==t[i-step]:
                    step+=2
                    counts[i]+=1     
                    # print(f"i:{i}",[i-step,i+step],f"len:{len(t)}")     
                # update l/r
                if i+step>r:
                    l,r=i-step,i+step
            # print(counts)
            return counts
        counts=helper(s)
        return sum(counts)