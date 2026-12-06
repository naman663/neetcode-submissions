class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        exp = []

        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                # append nums
                exp.append(int(token))
            else:
                # pop last two numbers (IN ORDER) to evaluate
                second_num = exp.pop()
                first_num = exp.pop()

                if token == '+':
                    exp_sum = first_num + second_num
                elif token == '-':
                    exp_sum = first_num - second_num
                elif token == '*':
                    exp_sum = first_num * second_num
                else:
                    exp_sum = int(first_num / second_num)
                exp.append(exp_sum)
        
        return exp[0]