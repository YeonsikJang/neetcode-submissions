class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {'+','-','*','/'}
        operands = []
        for t in tokens:
            if t not in operators:
                operands.append(int(t))

            else:
                second = operands.pop()
                first = operands.pop()

                if t == '+':
                    res = first + second

                elif t == '-':
                    res = first - second

                elif t == '*':
                    res = first * second

                else:
                    res = int(first / second)

                operands.append(res)
        
        return operands.pop()
                 
        