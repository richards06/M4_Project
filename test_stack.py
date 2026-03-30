from stack import Stack

s = Stack()

print("Pushing 10, 20, 30...")
s.push(10)
s.push(20)
s.push(30)

print("Peek (should be 30):", s.peek())
print("Size (should be 3):", s.size())

print("Pop (should be 30):", s.pop())
print("Pop (should be 20):", s.pop())
print("Pop (should be 10):", s.pop())

print("Is empty (should be True):", s.is_empty())