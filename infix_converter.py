from stack import Stack

class InfixToPostfixConverter:
    def __init__(self):
        self._stack = Stack()
        self._precedence = {
            "+": 1,
            "-": 1, 
            "*": 2,
            "/": 2
        }
        
    def _is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False
        
    def convert(self, expression):
        output = []
        self._stack = Stack()
        tokens = expression.split()
        
        for token in tokens:
            if self._is_number(token):
                output.append(token)
                
            elif token == "(":
                self._stack.push(token)
                
            elif token == ")":
                while not self._stack.is_empty() and self._stack.peek() != "(":
                    output.append(self._stack.pop())
                self._stack.pop()
                
            else:
                while (not self._stack.is_empty() and 
                       self._stack.peek() != "(" and 
                       self._precedence[self._stack.peek()] >= self._precedence[token]):
                    output.append(self._stack.pop())
                self._stack.push(token)
                
        while not self._stack.is_empty():
            output.append(self._stack.pop())
            
        return " ".join(output)