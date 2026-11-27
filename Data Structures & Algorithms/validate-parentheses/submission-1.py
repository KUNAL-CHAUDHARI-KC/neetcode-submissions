class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dicts = {')':'(', ']':'[', '}':'{'}

        for c in s:
            if c in dicts:
                if stack and stack[-1] == dicts[c]:
                    stack.pop(-1)
                else:
                    return False
            
            else:
                stack.append(c)
        
        return True if not stack else False

        