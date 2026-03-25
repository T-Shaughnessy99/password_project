# Password Strength Checker & Generator

A small Python project that checks password strength and generates secure passwords.

## Features

- Evaluates password strength as Weak, Medium, or Strong
- Checks for:
  - length
  - lowercase letters
  - uppercase letters
  - numbers
  - special characters
- Generates secure random passwords
- Provides suggestions to improve weak passwords

## How it works

The script gives two options:
1. Check the strength of a password entered by the user
2. Generate a secure password of a chosen length

Password strength is based on common security criteria such as length and character variety.

## Run it

```bash
python password_tool.py
```

## Example usage

### Check a password
```text
Choose an option (1 or 2): 1
Enter a password to evaluate: Test123

Strength: Medium
Suggestions:
- Use at least 12 characters.
- Add special characters.
```

### Generate a password
```text
Choose an option (1 or 2): 2
Enter desired password length: 16

Generated password: X!7mQ@2pL#9zRt$1
```

## Technologies

- Python
- string
- random
