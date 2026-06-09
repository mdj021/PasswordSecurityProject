# Password Security Project

## Overview

The Password Security Project is a cybersecurity-based Python application that demonstrates password hashing, password strength analysis, and password cracking using a dictionary attack. The project helps users understand how passwords are stored securely and how weak passwords can be compromised.

## Features

- Generate password hashes using:
  - MD5
  - SHA-1
  - SHA-256
- Check password strength
- Demonstrate dictionary attack on hashed passwords
- Educational cybersecurity project
- Simple command-line interface

## Technologies Used

- Python 3
- hashlib
- re (Regular Expressions)

## Project Structure

```text
PasswordSecurityProject/
│
├── main.py
├── hashing.py
├── strength_checker.py
├── cracker.py
├── wordlist.txt
├── README.md
└── requirements.txt
```

## How It Works

### 1. Password Hashing

The user enters a password.

The application generates:
- MD5 Hash
- SHA-1 Hash
- SHA-256 Hash

### 2. Password Strength Analysis

The password is analyzed based on:
- Length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

The result is displayed as:
- Weak Password
- Medium Password
- Strong Password

### 3. Dictionary Attack

The generated MD5 hash is compared against hashes generated from passwords stored in `wordlist.txt`.

If a matching hash is found, the original password is identified.

## Example Output

```text
===== Password Security Project =====

Enter a password: mad@123

Generated Hashes:

MD5: fa2d73489104dda86841c6f1bbef0160
SHA1: fe1ea4fd23afc77ef5c9730a7921d2fc3eba2233
SHA256: 01faa9609ef9ea826c6fada79995c22e22da7370709e18309a83aecaa64be209

Password Strength: Medium Password

===== Password Cracking Demo =====

Cracked Password Result: mad@123
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/PasswordSecurityProject.git
```

Move into the project directory:

```bash
cd PasswordSecurityProject
```

Run the project:

```bash
python main.py
```

## Learning Outcomes

- Understanding Password Hashing
- Understanding MD5, SHA-1, and SHA-256
- Password Strength Evaluation
- Dictionary Attack Concepts
- Cybersecurity Fundamentals

## Disclaimer

This project is developed strictly for educational and cybersecurity awareness purposes. It should only be used in authorized and ethical environments.


