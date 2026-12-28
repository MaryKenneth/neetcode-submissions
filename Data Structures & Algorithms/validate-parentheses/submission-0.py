class Solution:
    def isValid(self, s: str) -> bool:
        closed = {")":"(", "}":"{", "]":"["}
        stack = []
        for b in s:
            if b in closed and not stack:
                return False
            elif b in closed and stack[-1] == closed[b]:
                stack.pop()
            elif b in closed.values():
                stack.append(b)
            elif b in closed and stack[-1] != closed[b]:
                return False
        return len(stack)==0 