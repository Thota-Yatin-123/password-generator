# Password Generator

A small command-line password generator written in Python. Choose a password length and decide whether to include letters, numbers, and special characters.

## Features

- Choose the desired password length.
- Include uppercase and lowercase letters.
- Optionally include digits.
- Optionally include special characters: `@ # $ % ^ & *`.
- Generate a password using a random selection from the enabled character groups.

## Requirements

- Python 3

The project uses only Python's standard library (`random` and `string`).

## Run

Clone the repository:

```bash
git clone https://github.com/Thota-Yatin-123/password-generator.git
cd password-generator
```

Run the script:

```bash
python3 PasswordGenerator.py
```

Follow the prompts to enter a password length and choose which character groups to include. Enter `Y` or `N` for each option. The generated password is printed in the terminal.

## How it works

The script builds a list of enabled character groups, then uses `random.choice()` to select a group and a character from that group for each position in the password.

## Limitations

- At least one character group must be enabled.
- The script expects a valid positive integer for the password length.
- Character-group selection is random, so it does not guarantee that every enabled group appears in the result.
- Python's `random` module is not designed for cryptographic use. Do not rely on this project to generate passwords for sensitive accounts.

## Concepts practised

- Python input and basic validation
- Strings, lists, and loops
- The `random` and `string` modules
- Building program behaviour from user-selected options
