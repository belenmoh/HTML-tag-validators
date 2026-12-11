from stack import Stack

class Validator:
    def __init__(self, tokens):
        self.tokens = tokens
        self.stack = Stack()
        self.error_message = None

    def set_error(self, message, line):
        self.error_message = f"Error on line {line}: {message}"
        return False

    def validate_doctype(self):
        doctype_tokens = []

        for token in self.tokens:
            if token.token_type == "DOCTYPE":
                doctype_tokens.append(token)

        if len(doctype_tokens) != 1:
            line = doctype_tokens[0].line if doctype_tokens else 1
            return self.set_error(
                "Document must contain exactly one DOCTYPE",
                line
            )

        doctype = doctype_tokens[0]
        
        if doctype.value.lower() != "html":
            return self.set_error(
                "Invalid DOCTYPE declaration",
                doctype.line
            )

        html_token = None

        for token in self.tokens:
            if token.token_type == "OPEN_TAG" and token.value == "html":
                html_token = token
                break

        if html_token is None:
            return self.set_error("Missing HTML root element", 1)

        doctype_index = self.tokens.index(doctype)
        html_index = self.tokens.index(html_token)

        if doctype_index > html_index:
            return self.set_error(
                "DOCTYPE must appear before HTML",
                doctype.line
            )

        for token in self.tokens[:doctype_index]:
            if token.token_type == "COMMENT":
                continue
            if token.token_type == "TEXT" and not token.value.strip():
                continue
            return self.set_error(
                "DOCTYPE must appear before other HTML content",
                token.line
            )

        return True