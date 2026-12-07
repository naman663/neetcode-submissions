class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        exp = []

        for token in tokens:
            if token.isalnum():
                # append nums
                exp.append(token)
            else:
                if token == '/':
                    token = '//'

                # pop last two numbers (IN ORDER) to evaluate
                second_num = exp.pop()
                first_num = exp.pop()

                exp_sum = eval(first_num + " " + token + " " + second_num)
                exp.append(str(exp_sum))
        
        return exp_sum