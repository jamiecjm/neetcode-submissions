class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = set(['+', '-', '*', '/'])

        for t in tokens:
            if t not in operators:
                stack.append(int(t))
            else:
                o1, o2 = stack.pop(), stack.pop()
                match t:
                    case '+':
                        res = o2 + o1
                    case '-':
                        res = o2 - o1
                    case '*':
                        res = o2 * o1
                    case '/':
                        res = int(float(o2) / o1)
                stack.append(res)
        return stack[-1]