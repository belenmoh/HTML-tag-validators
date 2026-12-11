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

    def validate_structure(self):
        parents = []
        root_seen = False
        root_closed = False
        head_seen = False
        head_closed = False
        body_seen = False
        body_closed = False

        for token in self.tokens:
            token_type = token.token_type
            name = token.value.lower()

            if token_type in ["COMMENT", "DOCTYPE"]:
                continue

            if token_type == "TEXT":
                if not parents or parents[-1] == "html":
                    if token.value.strip():
                        return self.set_error(
                            "Unexpected text outside HEAD or BODY",
                            token.line
                        )
                continue

            if token_type == "OPEN_TAG":
                if root_closed:
                    return self.set_error(
                        "Content found after HTML root",
                        token.line
                    )
                if name == "html":
                    if root_seen or parents:
                        return self.set_error(
                            "Multiple or misplaced HTML root elements",
                            token.line
                        )

                    root_seen = True
                elif name == "head":
                    if not parents or parents[-1] != "html":
                        return self.set_error(
                            "HEAD must be directly inside HTML",
                            token.line
                        )
                    if head_seen or body_seen:
                        return self.set_error(
                            "HEAD must appear exactly once before BODY",
                            token.line
                        )
                    head_seen = True

                elif name == "body":
                    if not parents or parents[-1] != "html":
                        return self.set_error(
                            "BODY must be directly inside HTML",
                            token.line
                        )
                    if not head_seen or not head_closed:
                        return self.set_error(
                            "HEAD must appear before BODY",
                            token.line
                        )
                    if body_seen:
                        return self.set_error(
                            "BODY must appear exactly once",
                            token.line
                        )
                    body_seen = True
                else:
                    if not any(
                        parent == "head" or parent == "body"
                        for parent in parents
                    ):
                        return self.set_error(
                            "Element must be inside HEAD or BODY",
                            token.line
                        )
                parents.append(name)

            elif token_type == "VOID_TAG":
                if not any(
                    parent == "head" or parent == "body"
                    for parent in parents
                ):
                    return self.set_error(
                        "Void element must be inside HEAD or BODY",
                        token.line
                    )

            elif token_type == "CLOSE_TAG":
                if name == "head":
                    head_closed = True
                elif name == "body":
                    body_closed = True
                elif name == "html":
                    root_closed = True
                if parents and parents[-1] == name:
                    parents.pop()

        if not root_seen:
            return self.set_error("Missing HTML root element", 1)
        if not head_seen:
            return self.set_error("Missing HEAD element", 1)
        if not body_seen:
            return self.set_error("Missing BODY element", 1)
        if not head_closed:
            return self.set_error("HEAD element is not closed", 1)
        if not body_closed:
            return self.set_error("BODY element is not closed", 1)
        if not root_closed:
            return self.set_error("HTML root is not closed", 1)
        return True

    def validate_tags(self):
        self.stack = Stack()

        for token in self.tokens:
            if token.token_type == "ERROR":
                return self.set_error(token.value, token.line)
            if token.token_type == "OPEN_TAG":
                self.stack.push((token.value, token.line))
            elif token.token_type == "CLOSE_TAG":
                if self.stack.is_empty():
                    return self.set_error(
                        "Unexpected closing tag: " + token.value,
                        token.line
                    )

                top_tag = self.stack.peek()
                if top_tag[0] != token.value:
                    return self.set_error(
                        "Mismatched closing tag: " + token.value,
                        token.line
                    )
                self.stack.pop()

        if not self.stack.is_empty():
            unclosed_tag = self.stack.peek()
            return self.set_error(
                "Unclosed tag: " + unclosed_tag[0],
                unclosed_tag[1]
            )
        return True

    def validate(self):
        if not self.validate_doctype():
            return self.error_message

        if not self.validate_structure():
            return self.error_message

        if not self.validate_tags():
            return self.error_message

        return "Valid HTML under the assignment rules."