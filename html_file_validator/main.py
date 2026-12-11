
import sys

from tokenizer import Tokenizer
from validator import Validator


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <html_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    if not file_path.lower().endswith(".html"):
        print("Error: Please provide an HTML file.")
        sys.exit(1)

    # Read the HTML file
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            html_source = file.read()
    except FileNotFoundError:
        print("Error: File not found.")
        sys.exit(1)
    except PermissionError:
        print("Error: Permission denied.")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Error: Unable to read file using UTF-8 encoding.")
        sys.exit(1)
    except OSError as error:
        print("Error reading file:", error)
        sys.exit(1)

    # Create tokenizer
    tokenizer = Tokenizer(html_source)
    tokens = tokenizer.tokenize()
    for token in tokens:
        if token.token_type == "ERROR":
            print(f"Error on line {token.line}: {token.value}")
            sys.exit(1)

    # Create validator
    validator = Validator(tokens)
    result = validator.validate()
    print(result)

    if result != "Valid HTML under the assignment rules.":
        sys.exit(1)

if __name__ == "__main__":
    main()
