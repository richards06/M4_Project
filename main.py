from infix_converter import InfixToPostfixConverter
from postfix_evaluator import PostfixEvaluator

def main():
    converter = InfixToPostfixConverter()
    evaluator = PostfixEvaluator()
    
    expressions = [
        "( 5 + 3 ) * 8",
        "8 - 2 + 3",
        "5 + 3 * 8",
        "6 / 2 + 3"
    ]
    
    for expr in expressions:
        postfix = converter.convert(expr)
        result = evaluator.evaluate(postfix)
        
        print("Infix:     ", expr)
        print("Postfix:   ", postfix)
        print("Result:    ", result)
        print()
        
if __name__ == "__main__":
    main()