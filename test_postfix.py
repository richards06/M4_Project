from postfix_evaluator import PostfixEvaluator

e = PostfixEvaluator()

tests = [
    "5 3 +",
    "8 2 - 3 +",
    "5 3 8 * +",
    "6 2 / 3 +"
]

for expr in tests:
    print(expr, "=", e.evaluate(expr))
    