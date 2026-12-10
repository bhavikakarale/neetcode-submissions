class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]: #if last added bracket is closing bracket
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c) #if its opening bracket
        return True if not stack else False
