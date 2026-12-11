class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        
        patterns = {")": "(", "}": "{", "]": "["}
        stack = []

        for char in s:
            if char in patterns:
                if not stack or stack[-1] != patterns[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return not stack
