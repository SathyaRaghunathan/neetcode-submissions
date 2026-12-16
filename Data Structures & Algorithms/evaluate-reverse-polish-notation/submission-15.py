class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def dfs():
            char = tokens.pop()
            if char not in "+-*/":
                return int(char)
            
            right = dfs()
            left = dfs()

            if char == "+":
                return int(left + right)
            elif char == "-":
                return int(left - right)
            elif char == "*":
                return int(left *right)
            else:
                return int(left/right)


        return dfs()