class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdir=dict()
        tdir=dict()
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            sdir[s[i]]=sdir.get(s[i],0)+1
            tdir[t[i]]=tdir.get(t[i],0)+1
        return sdir==tdir

            