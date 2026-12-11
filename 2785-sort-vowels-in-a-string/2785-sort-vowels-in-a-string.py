class Solution:
    def sortVowels(self, s: str) -> str:
        l=[]
        v=['a','e','i','u','o','A','E','I',"O",'U']
        s=list(s)
        for i in s:
            if i in v:
                l.append(i)
        l.sort()
        b=0
        for i in range(len(s)):
            if s[i] in v:
                s[i]=l[b]
                b+=1
        return "".join(s)