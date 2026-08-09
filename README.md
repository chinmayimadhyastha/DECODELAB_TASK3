# 🔐 Secure Password Generator

A Python-based secure password generator developed as **Project 3** of the DecodeLabs Industrial Training Program.

The project focuses on Python module integration, string manipulation, secure random generation, input validation, and password entropy calculation.

## 📌 Project Overview

The Secure Password Generator allows users to generate strong and customizable passwords by selecting their preferred password length and character types.

The application uses Python's built-in `secrets` module for secure random generation and the `string` module for standard character sets.

The generator also ensures that at least one character from every selected character category is included in the final password.

## ✨ Features

- 🔐 Cryptographically secure password generation using `secrets`
- 📏 Password length validation
- 🔢 Supports password lengths from 15 to 64 characters
- 🔠 Uppercase letters
- 🔡 Lowercase letters
- 🔢 Numbers
- 🔣 Special characters
- ✅ Guarantees at least one character from every selected category
- 🔀 Securely shuffles generated characters
- 📊 Password entropy calculation
- 🛡️ Security-level classification
- ⚠️ Handles invalid user input
- 💻 Simple command-line interface

## 🛠️ Technologies Used

- **Python 3**
- `secrets` — secure random number generation
- `string` — predefined character sets
- `math` — entropy calculation

## 📂 Project Structure

    P3/
    │
    ├── password_generator.py
    ├── README.md
    ├── requirements.txt
    └── .gitignore

## 🔄 How It Works

The program follows these steps:

1. The user enters the required password length.
2. The program validates that the length is between 15 and 64 characters.
3. The user chooses which character categories to include.
4. The program builds a character set based on the selected categories.
5. At least one character from every selected category is guaranteed.
6. The remaining characters are generated using `secrets.choice()`.
7. The generated characters are securely shuffled.
8. The characters are combined using `''.join()`.
9. The password entropy is calculated.
10. The generated password, entropy, and security level are displayed.

## 📊 Entropy Calculation

The program estimates password entropy using the formula:

    E = L × log₂(R)

Where:

- `E` = Estimated entropy in bits
- `L` = Password length
- `R` = Number of possible characters in the character pool

For example, using all four character categories gives a character pool of 94 characters.

For a 20-character password:

    E = 20 × log₂(94)
      ≈ 131.09 bits

The program then classifies the password based on its estimated entropy.

## 🛡️ Security Levels

| Entropy | Security Level |
|---|---|
| 100+ bits | Very Strong |
| 80–99 bits | Strong |
| 60–79 bits | Moderate |
| Below 60 bits | Weak |

## 🔒 Security Considerations

The project uses Python's `secrets` module for password generation rather than the standard `random` module.

The `secrets` module is designed for generating cryptographically strong random values and is therefore more appropriate for security-sensitive applications such as password generation.

The program also guarantees that each selected character category appears at least once in the generated password.

## 🧪 Example

    ==================================================
               SECURE PASSWORD GENERATOR
    ==================================================

    Enter password length (15-64): 20
    Include uppercase letters? [Y/n]: Y
    Include lowercase letters? [Y/n]: Y
    Include numbers? [Y/n]: Y
    Include special characters? [Y/n]: Y

    Generating secure password...

    ==================================================
                    RESULT
    ==================================================

    Password       : x=VczeH:JaKDpIQ.[d9
    Length         : 20
    Character pool : 94 characters
    Entropy        : 131.09 bits
    Security level : Very Strong

    ==================================================

> Note: Passwords are randomly generated, so the output will be different every time the program is executed.

## ⚠️ Input Validation

The program handles several invalid-input scenarios.

### Invalid Password Length

Lengths below 15 or above 64 are rejected.

    Enter password length (15-64): 8
    Please enter a length between 15 and 64.

### Non-Numeric Input

Non-numeric input is handled safely.

    Enter password length (15-64): abc
    Invalid input. Please enter a number.

### No Character Categories Selected

If the user disables every character category, the program prevents password generation.

    Error: At least one character type must be selected.

## 📚 Learning Outcomes

This project helped practice the following Python concepts:

- Importing and using Python modules
- Working with the `secrets` module
- Working with the `string` module
- String manipulation
- Functions
- Conditional statements
- Loops
- List comprehensions
- Exception handling
- User input validation
- Secure random generation
- Secure character shuffling
- Password entropy calculation
- Command-line application development

## 🚀 Future Improvements

Possible future enhancements include:

- Password strength meter
- Copy-to-clipboard functionality
- Graphical user interface
- Password history
- Custom special-character selection
- Multiple password generation
- Exporting generated passwords
- Additional password-security analysis

## 👩‍💻 Author

**Chinmayi S Madhyastha**

### GitHub Repository

https://github.com/chinmayimadhyastha/DECODELAB_TASK3.git

---

## 📜 Project Information

**DecodeLabs Industrial Training Program — Project 3**

**Project:** Random Password Generator

**Domain:** Python Programming