class Solution:
    def longestPalindrome(self, s: str) -> str:
        def manacher(s):
            t='#'+'#'.join(list(s))+'#'
            p=[0]*len(t)
            l,r=0,0
            for i in range(len(t)):
                p[i]=min(r-i,p[l+(r-i)]) if r>i else 0
                while (i-p[i]-1>=0 and i+p[i]+1<len(t) and 
                        t[i-p[i]-1]==t[i+p[i]+1]):
                    p[i]+=1
                if i+p[i]>r:
                    l,r=i-p[i],i+p[i]
            return p
        p=manacher(s)
        print(p)
        radius_t,center_t=max((v,i) for i,v in enumerate(p))
        left_s=(center_t-radius_t)//2
        return s[left_s:left_s+radius_t]