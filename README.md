# HTML File Validator

## Description
A Python command-line application that checks HTML files for structural and syntax errors using a stack data structure.

## Project Structure
```text
html_file_validator/
│
├── main.py
├── stack.py
├── tokenizer.py
├── validator.py
├── test_validator.py
├── README.md
│
└── samples/
    ├── valid.html
    └── invalid.html
```

## Requirements
- Python 3
- No external libraries required.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run a valid HTML file:

```bash
python main.py samples/valid.html
```

4. Run an invalid HTML file:

```bash
python main.py samples/invalid.html
```

## Expected Results

- Valid HTML: `Valid HTML under the assignment rules.`
- Invalid HTML: Displays an error message with the line number.

## Data Structure Used
The project uses a Stack implemented with a Python list to track opening HTML tags and verify that closing tags match correctly.

## Testing
The `test_validator.py` file contains tests for:
- Stack operations
- Tokenizer functionality
- HTML validation using valid and invalid sample files.