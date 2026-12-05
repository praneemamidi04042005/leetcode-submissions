class Solution:
    def resultingString(self, s: str) -> str:
        l=[]
        for i in s:
            if len(l)==0:
                l.append(i)
            elif abs(ord(l[-1])-ord(i))==1 or (l[-1]=='a' and i=='z') or (l[-1]=='z' and i=='a'):
                l.pop()
            else:
                l.append(i)
        if  l:
            return ''.join(l)
        else:
            return ''

        