# testing the stack implementation
from stack import Stack
stack = Stack()

print("Test 1:", stack.is_empty())

stack.push("html")
print("Test 2:", stack.peek())

stack.push("body")
print("Test 3:", stack.peek())

print("Test 4:", stack.pop())

print("Test 5:", stack.peek())

print("Test 6:", stack.is_empty())

# testing the tokenizer implementation
from tokenizer import Tokenizer
print("\n--- TOKENIZER TESTS ---")

html_code = """<!DOCTYPE html>
<html>
<head>
    <title>Test Page</title>
</head>
<body>
    <h1>Hello</h1>
    <br>
</body>
</html>
"""

tokenizer = Tokenizer(html_code)
tokens = tokenizer.tokenize()

for token in tokens:
    print(token)

# testing the validator implementation
from validator import Validator

print("\n--- VALIDATOR TESTS ---")

# Test 1: Valid
file = open("samples/valid.html", "r", encoding="utf-8")
valid_html = file.read()
file.close()

tokenizer = Tokenizer(valid_html)
tokens = tokenizer.tokenize()

validator = Validator(tokens)
print("Test 1:", validator.validate())


# Test 2: Invalid
file = open("samples/invalid.html", "r", encoding="utf-8")
invalid_html = file.read()
file.close()

tokenizer = Tokenizer(invalid_html)
tokens = tokenizer.tokenize()

validator = Validator(tokens)
print("Test 2:", validator.validate())