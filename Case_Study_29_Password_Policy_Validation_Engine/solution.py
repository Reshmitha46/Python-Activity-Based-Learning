# Case Study 29: Password Policy Validation Engine
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists

print("=" * 68)
print("        CASE STUDY 29: PASSWORD POLICY VALIDATION ENGINE")
print("=" * 68)

MIN_LENGTH = 8
SPECIAL_CHARS = "!@#$%^&*()-_=+[]{};:,.<>?/"
PROHIBITED_SUBSTRINGS = ["password", "1234", "admin", "qwerty", "letmein", "user"]

print("Select Input Mode:")
print("1. Evaluate Sample Password Batch")
print("2. Evaluate Custom Passwords")
mode = input("Enter choice (1 or 2): ").strip()

passwords = []

if mode == "1":
    passwords = [
        "Campus@2026",
        "pass123",
        "Admin@9999",
        "aaaBB11!",
        "NoSpecial123",
        "Valid Pass@1",
        "Pyth0n#Lab9"
    ]
elif mode == "2":
    cnt_str = input("Enter number of passwords to validate: ").strip()
    if not cnt_str.isdigit() or int(cnt_str) <= 0:
        print("Error: Count must be a positive integer.")
    else:
        cnt = int(cnt_str)
        for i in range(cnt):
            pwd = input(f"Enter password {i + 1}: ")
            passwords.append(pwd)
else:
    print("Invalid mode selected.")

if len(passwords) > 0:
    passed_count = 0
    failed_count = 0

    print("\n" + "-" * 68)
    print("POLICY EVALUATION RESULTS")
    print("-" * 68)

    for idx in range(len(passwords)):
        pwd = passwords[idx]
        failures = []

        # Rule 1: Minimum length & no spaces
        if len(pwd) < MIN_LENGTH:
            failures.append(f"Minimum length failed: length is {len(pwd)}, required >= {MIN_LENGTH}.")

        has_space = False
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False

        for ch in pwd:
            if ch == " ":
                has_space = True
            elif ch.isupper():
                has_upper = True
            elif ch.islower():
                has_lower = True
            elif ch.isdigit():
                has_digit = True
            elif ch in SPECIAL_CHARS:
                has_special = True

        if has_space:
            failures.append("Whitespace prohibited: password must not contain spaces.")

        # Rule 2: Character categories
        if not has_upper:
            failures.append("Missing uppercase letter (A-Z).")
        if not has_lower:
            failures.append("Missing lowercase letter (a-z).")
        if not has_digit:
            failures.append("Missing numeric digit (0-9).")
        if not has_special:
            failures.append("Missing special character (!@#$%^&*()-_=+ etc.).")

        # Rule 3: Repetition (3 or more identical consecutive characters)
        has_triple_repeat = False
        repeat_char = ""
        for i in range(len(pwd) - 2):
            if pwd[i] == pwd[i + 1] and pwd[i + 1] == pwd[i + 2]:
                has_triple_repeat = True
                repeat_char = pwd[i]
                break
        if has_triple_repeat:
            failures.append(f"Excessive repetition: character '{repeat_char}' repeats 3+ times consecutively.")

        # Rule 4: Prohibited substrings (case-insensitive)
        lower_pwd = pwd.lower()
        found_banned = []
        for sub in PROHIBITED_SUBSTRINGS:
            if sub in lower_pwd:
                found_banned.append(sub)
        if len(found_banned) > 0:
            failures.append("Contains prohibited substring(s): " + ", ".join(found_banned) + ".")

        print(f"\n[{idx + 1}] Password: '{pwd}'")
        if len(failures) == 0:
            passed_count = passed_count + 1
            print("    Status  : PASS (Strong - All policy rules satisfied)")
        else:
            failed_count = failed_count + 1
            print(f"    Status  : FAIL ({len(failures)} rule violation(s))")
            for f_idx in range(len(failures)):
                print(f"      - {failures[f_idx]}")

    print("\n" + "=" * 68)
    print("VALIDATION SUMMARY")
    print("=" * 68)
    print(f"Total Evaluated : {len(passwords)}")
    print(f"Passed          : {passed_count}")
    print(f"Failed          : {failed_count}")
