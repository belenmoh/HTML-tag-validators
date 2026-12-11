from stack import Stack

class Validator:
    def __init__(self, tokens):
        self.tokens = tokens
        self.stack = Stack()
        self.error_message = None

    def set_error(self, message, line):
        self.error_message = f"Error on line {line}: {message}"
        return False