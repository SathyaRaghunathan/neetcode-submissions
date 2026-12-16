class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for char in tokens:
            if stack and char == "+":
                v1,v2 = stack.pop(),stack.pop()
                res = int(v1) + int(v2)
                stack.append(res)
            elif stack and char == "-":
                v1,v2 = stack.pop(),stack.pop()
                res = int(v2) - int(v1)
                stack.append(res)
            elif stack and char == "*":
                v1,v2 = stack.pop(),stack.pop()
                res = int(v1) * int(v2)
                stack.append(res)
            elif stack and char == "/":
                v1,v2 = stack.pop(),stack.pop()
                res = int(float(v2)/v1)
                stack.append(res)
            else:
                stack.append(int(char))
        return int(stack[-1])