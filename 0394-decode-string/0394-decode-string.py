class Solution:
    def decodeString(self, s: str) -> str:
        nums=[]
        strg=[]
        numb=0
        for ch in s:
            if ch.isdigit():
                numb=numb*10 +int(ch)
            elif ch=='[':
                nums.append(numb)
                numb=0
                strg.append(ch)
            elif ch==']':
                temp=[]
                while strg[-1]!='[':
                    temp.append(strg.pop())
                strg.pop()
                count=nums.pop()
                temp.reverse()
                repeat="".join(temp)*count
                strg.append(repeat)
            else:
                strg.append(ch)
        return ''.join(strg)