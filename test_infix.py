from infix_converter import InfixToPostfixConverter
c = InfixToPostfixConverter()

tests = [
    "( 5 + 3 ) * 8",
    "8 - 2 + 3",
    "5 + 3 * 8",
    "6 / 2 + 3"
]

for expr in tests:
    print(expr, "=>", c.convert(expr))
    