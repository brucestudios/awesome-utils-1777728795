# Awesome Utils

A collection of useful Python utility functions for everyday programming tasks.

## Features

- String manipulation (reverse, palindrome check, vowel counting)
- Mathematical functions (factorial, Fibonacci)
- List utilities (flatten, remove duplicates, chunk, group by key)
- Well-tested with unit tests
- Easy to install and use

## Installation

```bash
pip install awesome-utils
```

Or install from source:

```bash
pip install .
```

## Usage

```python
from awesome_utils import reverse_string, is_palindrome, factorial

# Reverse a string
print(reverse_string("hello"))  # "olleh"

# Check palindrome
print(is_palindrome("A man, a plan, a canal: Panama"))  # True

# Calculate factorial
print(factorial(5))  # 120
```

## Running Tests

```bash
python -m unittest discover tests
```

## License

MIT

## Contributing

Feel free to submit issues or pull requests.
