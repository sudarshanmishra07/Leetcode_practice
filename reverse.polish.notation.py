class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stck=[]
        res = 0
        operators = ['+','-','*','/']
        import operator
        ops = {                         #maps operators to their operations
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
        }
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                stck.append(tokens[i])          #push number onto stack
            if tokens[i] in operators:
                if len(stck) == 0:
                    return False                #no operands available
                num2 = stck.pop()               #second operand
                num1 = stck.pop()               #first operand
                res = int(ops[tokens[i]](int(num1), int(num2)))     #aplly operator to two operands
                stck.append(res)
        return int(stck.pop())