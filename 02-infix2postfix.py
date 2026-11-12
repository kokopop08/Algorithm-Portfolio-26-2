import re

class InfixToPostfix:
    def __init__(self):
        self.stack = []
        self.output = []

    def precedence(self, op):
        if op in ('+', '-'):
            return 1
        elif op in ('*', '/'):
            return 2
        elif op == '^':
            return 3
        return 0

    def is_operand(self, token):
        return token.isalnum()

    def tokenization(self, expression):
        # 공백이 포함된 문자열이면 공백 기준 분리, 없으면 정규식으로 토큰 분리
        if ' ' in expression.strip():
            return expression.split()
        return re.findall(r'\d+|\w+|[+\-*/^()]', expression)

    def infix_to_postfix(self, expression):
        self.stack = []
        self.output = []
        tokens = self.tokenization(expression)

        for token in tokens:
            if self.is_operand(token):
                self.output.append(token)
            elif token == '(':
                self.stack.append(token)
            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())
                if self.stack:
                    self.stack.pop()  # '(' 제거
            else:  # Operator
                # 오른쪽 결합(^)은 스택 top의 우선순위가 더 클 때(>)만 pop
                # 왼쪽 결합(+, -, *, /)은 크거나 같을 때(>=) pop
                while self.stack and (
                    self.precedence(self.stack[-1]) > self.precedence(token)
                    if token == '^'
                    else self.precedence(self.stack[-1]) >= self.precedence(token)
                ):
                    self.output.append(self.stack.pop())
                self.stack.append(token)

        while self.stack:
            self.output.append(self.stack.pop())

        return ' '.join(self.output)


# -------------------------------
# 실행 테스트
# -------------------------------
converter = InfixToPostfix()

# 1. 왼쪽 결합 테스트
exp1 = "2 * 3 * 4"
print(f"{exp1} -> {converter.infix_to_postfix(exp1)}")
# 결과: 2 3 * 4 *

# 2. 거듭제곱(오른쪽 결합) 테스트
exp2 = "2 ^ 3 ^ 2"
print(f"{exp2} -> {converter.infix_to_postfix(exp2)}")
# 결과: 2 3 2 ^ ^

# 3. 혼합 식 테스트
exp3 = "A + B * C ^ D ^ E"
print(f"{exp3} -> {converter.infix_to_postfix(exp3)}")
# 결과: A B C D E ^ ^ * +