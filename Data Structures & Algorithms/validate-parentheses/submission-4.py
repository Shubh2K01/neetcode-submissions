class Solution:
    def isValid(self, s: str) -> bool:
        bracket = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        stack = []

        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                stack.append(s[i])
            else:
                if not stack:
                    return False
                open_brace = stack.pop()
                if open_brace != bracket[s[i]]:
                    return False
        if stack:
            return False
        return True