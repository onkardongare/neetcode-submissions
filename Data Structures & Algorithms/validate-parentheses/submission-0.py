class Solution:
    def isValid(self, s: str) -> bool:
        ls = list()
        
        for i in s:
            if ls:
                if (ls[-1] == '(' and i == ')') or (ls[-1] == '[' and i == ']') or (ls[-1] == '{' and i == '}'):
                        ls.pop()
                else:
                        ls.append(i)
            else:
                ls.append(i)  

        if len(ls) == 0:
            return True
        else:
            return False      