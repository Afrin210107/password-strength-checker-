# 🔐 Password Strength Checker using Python

This repository contains a Python program that rates a password as Weak, Medium or Strong and tells the user exactly how to make it stronger. The goal of this project is to learn how password rules work and how to handle passwords safely in code.

## 📌 Overview

In this setup, the program runs on your own computer and needs no internet connection. The password is typed in hidden using `getpass`, and it is never printed or saved. This approach is useful for learning, testing and quick password checks.

This is Task 1 of the VirtualWorks Cyber Security internship.

## ⚙️ Prerequisites

You need a computer with Python 3 installed. You can also use Google Colab if you do not want to install anything. No extra libraries are required, because `getpass` and `pathlib` come built into Python.

## 📥 Step 1: Get the Project

Clone the GitHub repository.

```
git clone https://github.com/YOUR-USERNAME/password-strength-checker.git
```

Move into the project directory.

```
cd password-strength-checker
```

## ▶️ Step 2: Run the Program

Start the password checker.

```
python password_checker.py
```

## ⌨️ Step 3: Type a Password

When you see `Password (hidden):`, type a password and press Enter. Nothing appears on screen while you type, which is correct. The program then prints the strength label, the score and advice for every rule that is missing.

## 🔍 What the Program Checks

The program checks the following rules:

- Length (12 or more characters is strong)
- Lowercase letters, uppercase letters, digits and special characters
- Comparison against a list of very common passwords such as `password`, `123456` and `qwerty`
- Long runs of the same character such as `aaaa` or `1111`

## 📊 How the Score Works

Every check adds or removes points, and the total score becomes the final label.

| Check | Points |
|---|---|
| Empty password, or found in the common-password list | Weak, score 0 (stops here) |
| Length 12 or more / 8 to 11 / under 8 | +2 / +1 / 0 |
| Has a lowercase letter | +1 |
| Has an uppercase letter | +1 |
| Has a digit | +1 |
| Has a special character | +1 |
| 3 or more of the same character in a row | -1 |

Labels: 6 = 🟢 Strong, 4 to 5 = 🟡 Medium, 0 to 3 = 🔴 Weak

The highest possible score is 6, so a Strong password must be at least 12 characters long and use all four character types with no repeated runs.

## 🧪 Test Results

All passwords below are made up for testing. Never test a real password you use anywhere.

| Password | Label | Score | Advice shown |
|---|---|---|---|
| `password123` | 🔴 Weak | 0 | On the common-password list |
| `Summer2026` | 🟡 Medium | 4 | Use 12+ characters; add a special character |
| `aaaaaaaaaaaa` | 🔴 Weak | 2 | Add uppercase, digit and special character; avoid repeats |
| `MyDogLovesBiscuits!` | 🟡 Medium | 5 | Add a digit |
| `River-Lamp-Cloud-42` | 🟢 Strong | 6 | None |
| `Kx9#mP2$vL5@nQ8!` | 🟢 Strong | 6 | None |

## 🔒 Privacy and Safety

The password is read with `getpass`, so it does not appear on screen. The program never prints the password, never writes it to a file and never saves it in a log.

## 📝 Notes

- The common-password list is short, so it cannot catch every weak password.
- The tool checks rules, not true randomness, so a pattern like `Summer2026` can still score Medium.
- It does not check whether a password has appeared in a data breach.
- This is a learning project and should not replace a real password manager.

## 💡 What I Learned

- Why length and unpredictability matter more than clever substitutions
- How attackers try common passwords first, then brute force
- How to read hidden input safely with `getpass`
- How to break a program into small functions and checks

## 👨‍💻 Author

Afrin Herehal
















