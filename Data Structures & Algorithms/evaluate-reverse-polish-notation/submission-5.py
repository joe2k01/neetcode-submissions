operands = set(["+", "-", "*", "/"])

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        arguments = []

        for token in tokens:
            if token not in operands:
                arguments.append(int(token))
            else:
                right, left = arguments.pop(), arguments.pop()

                temp = None
                if token == "+":
                    temp = left + right
                elif token == "-":
                    temp = left - right
                elif token == "*":
                    temp = left * right
                else:
                    temp = int(left / right)
                
                # print(f"{left} {token} {right} = {temp}")
                
                arguments.append(temp)
        
        return arguments.pop()