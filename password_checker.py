
Password Strength Checker

As a beginner Python project that evaluates password strength using basic security rules.

The program checks whether a password meets important criteria, including:

- Minimum password length
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character

It classifies passwords as Weak, Moderate, or Strong based on the checks they pass.

Technologies Used: Python, Regular Expressions ("re")

Purpose: This project demonstrates basic Python programming, input validation, and introductory cybersecurity concepts.

Note: This is an educational project and does not replace professional password-security tools.
    import re

def check_password(p):
    score = 0

    if len(p) >= 8:
        score += 1

    if re.search(r"[A-Z]", p):
        score += 1

    if re.search(r"[a-z]", p):
        score += 1

    if re.search(r"[0-9]", p):
        score += 1

    if re.search(r"[^A-Za-z0-9]", p):
        score += 1

    if score <= 2:
        return "Weak 🔴"
    elif score <= 4:
        return "Moderate 🟡"
    else:
        return "Strong 🟢"


if __name__ == "__main__":
    password = input("Enter password: ")
    print(check_password(password))
