class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {")":"(", "}":"{", "]":"["}
        stack = []

        for char in s:
            if char in close_to_open:
                # closing
                if len(stack) == 0 or stack[-1] != close_to_open[char]:
                    return False
                else:
                    stack.pop()
            else:
                # opening
                stack.append(char)
        if stack != []:
            return False
        return True