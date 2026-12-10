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

    def read_text(self):
        start_line = self.line
        text = ""

        while self.current_char() and self.current_char() != "<":
            text += self.current_char()
            self.advance()

        if text:
            token = Token("TEXT", text, start_line)
            self.tokens.append(token)

    def read_opening_tag(self):
        start_line = self.line

        self.advance()
        tag_content = ""
        while self.current_char() and self.current_char() != ">":
            tag_content += self.current_char()
            self.advance()

        if self.current_char() == "":
            return
            
        self.advance()
        tag_name = tag_content.strip().split()[0]

        token = Token("OPEN_TAG", tag_name.lower(), start_line)
        self.tokens.append(token)

    def read_closing_tag(self):
        start_line = self.line

        self.advance()
        self.advance()

        tag_name = ""
        while self.current_char() and self.current_char() != ">":
            tag_name += self.current_char()
            self.advance()

        if self.current_char() == "":
            return

        self.advance()
        tag_name = tag_name.strip().lower()

        token = Token("CLOSE_TAG", tag_name, start_line)
        self.tokens.append(token)

    def read_comment(self):
        start_line = self.line

        for i in range(4):
            self.advance()

        comment_text = ""
        while self.current_char():
            if self.source[self.position:self.position + 3] == "-->":
                for i in range(3):
                    self.advance()

                token = Token("COMMENT", comment_text, start_line)
                self.tokens.append(token)
                return
            comment_text += self.current_char()
            self.advance()

    def read_doctype(self):
        start_line = self.line

        for i in range(9):
            self.advance()

        doctype_text = ""
        while self.current_char() and self.current_char() != ">":
            doctype_text += self.current_char()
            self.advance()

        if self.current_char() == "":
            return

        self.advance()

        doctype_text = doctype_text.strip().lower()
        token = Token("DOCTYPE", doctype_text, start_line)
        self.tokens.append(token)

source = "<!DOCTYPE html>"

tokenizer = Tokenizer(source)
tokenizer.read_doctype()

for token in tokenizer.tokens:
    print(token)
