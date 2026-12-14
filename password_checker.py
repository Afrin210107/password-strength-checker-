"""Password strength checker (skeleton). Complete the TODOs.
Run: python password_checker.py
The password is read with getpass, so it is not shown, and it is never printed or saved.
"""
from getpass import getpass
from pathlib import Path


def load_common(path="common_passwords.txt"):
    """Return a set of common passwords in lower case (lines starting with # are skipped)."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def check(password, common):
    """Return (label, score, advice) where advice is a list of specific tips."""
    advice = []
    score = 0

    if password == "":
        return "Weak", 0, ["Enter a password."]
    if password.lower() in common:
        return "Weak", 0, ["This password is on the list of very common passwords; attackers try these first."]

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        advice.append(f"Use at least 12 characters (yours has {len(password)}).")
    else:
        advice.append(f"Use at least 12 characters (yours has {len(password)}).")

    if any(c.islower() for c in password):
        score += 1
    else:
        advice.append("Add a lowercase letter.")
    if any(c.isupper() for c in password):
        score +=1
    else:
        advice.append("Add an uppercase letter.")

    if any(c.isdigit() for c in password):
            score +=1
    else:
         advice.append("Add a digit (0-9).")

    if any(not c.isalnum() for c in password):
         score +=1
    else:
        advice.append("Add a special character (like ! @ # $).")

    for i in range(len(password) - 2):
        if password[i] == password[i + 1] == password[i + 2]:
            score -= 1
            advice.append("Avoid repeating the same character 3 or more times in a row.")
            break

    if score >= 6:
        label = "Strong"
    elif score >= 4:
        label = "Medium"
    else:
        label = "Weak"

    return label, score, advice


def main():
    common = load_common()
    password = getpass("Password (hidden): ")
    label, score, advice = check(password, common)
    print(f"Strength: {label} (score {score})")   # never print the password itself
    for tip in advice:
        print(" -", tip)


if __name__ == "__main__":
    main()
