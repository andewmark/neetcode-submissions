class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {"}":"{", ")":"(", "]":"["}
        if s:
            for c in s:
                if stack:
                    if brackets.get(c) == stack[-1]:
                        stack.pop()
                    else:
                        stack.append(c)
                else:
                    stack.append(c)
        if stack:
            return False
        return True
    
