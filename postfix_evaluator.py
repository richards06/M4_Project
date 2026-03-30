from stack import Stack

class PostfixEvaluator:
    def __init__(self):
        self._stack = Stack()
        
    def _is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False
        
    def evaluate(self, expression):
        self._stack = Stack()
        tokens = expression.split()
        
        for token in tokens:
            if self._is_number(token):
                value = float(token)
                self._stack.push(value)
            elif token in {"+", "-", "*", "/"}:
                if self._stack.size() < 2:
                    raise ValueError("Insufficient operands for operator")
                right = self._stack.pop()
                left = self._stack.pop()
                
                if token == "+":
                    result = left + right
                elif token == "-":
                    result = left - right
                elif token == "*":
                    result = left * right
                else:
                    result = left / right
                    
                self._stack.push(result)
            else:
                raise ValueError(f"Invalid token: {token}")
            
        if self._stack.size() != 1:
            raise ValueError("Invalid postfix expression")
        
        return self._stack.pop()
    