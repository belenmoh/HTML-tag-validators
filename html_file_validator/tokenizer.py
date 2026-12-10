class Token:
    def __init__(self, token_type, value, line):
        self.token_type = token_type
        self.value = value
        self.line = line

    def __str__(self):
        return f"{self.token_type}: {self.value} (Line: {self.line})"

class Tokenizer:
    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1
        self.tokens = []

    def current_char(self):
        if self.position >= len(self.source):
            return ""
        return self.source[self.position]

    def advance(self):
        if self.current_char() == "\n":
            self.line += 1
        self.position += 1

    def skip_whitespace(self):
        while self.current_char() and self.current_char().isspace():
            self.advance()


if __name__ == "__main__":
    source = "Hello\nWorld"
    tokenizer = Tokenizer(source)
    print(tokenizer.current_char())

    tokenizer.advance()
    print(tokenizer.current_char())

    tokenizer.advance()
    tokenizer.advance()
    tokenizer.advance()
    tokenizer.advance()

    tokenizer.skip_whitespace()
    print(tokenizer.current_char())
    print(tokenizer.line)
