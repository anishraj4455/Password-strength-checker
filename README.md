# Hello, I'm Anish Raj just learned python and this is my first project.
# The is just related to password strength checker.
# password should be long and not easily to be hace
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
