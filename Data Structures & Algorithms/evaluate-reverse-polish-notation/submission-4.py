class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        operator = ["+", "-", "*", "/"]
        n = len(tokens)
        stack_num = []
        if n < 2:
            return int(tokens[0])
        for i in range(n):
            if tokens[i] in operator:
                n1 = stack_num[-1]
                n2 = stack_num[-2]
                stack_num.pop()
                stack_num.pop()
                if tokens[i] == "+":
                    result = int(n1) + int(n2)
                elif tokens[i] == "-":
                    result = int(n2) - int(n1)
                elif tokens[i]== "*":
                    result = int(n1) * int(n2)
                else:
                    result = int(int(n2) / int(n1))
                stack_num.append(result)
            else:
                stack_num.append(tokens[i])
        return stack_num[0]


        

                

        
    


        