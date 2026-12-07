class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        exp = []
        exp_sum = tokens[0]

        for token in tokens:
            if token.isalnum():
                exp.append(token)
            else:
                exp_sum = eval(str(exp_sum) + " " + token + " " + exp.pop())
        
        return exp_sum