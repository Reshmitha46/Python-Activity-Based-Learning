# Case Study 27: Advanced Numeric Pattern Generator
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Nested Loops, Pattern Generation, Strings

print("=" * 68)
print("        CASE STUDY 27: ADVANCED NUMERIC PATTERN GENERATOR")
print("=" * 68)

print("Available Patterns:")
print("1. Hollow Numeric Diamond")
print("2. Symmetric Palindromic Number Diamond")

choice = input("Select pattern type (1 or 2): ").strip()
dim_str = input("Enter pattern dimension N (integer from 2 to 9): ").strip()

if choice != "1" and choice != "2":
    print("Error: Invalid pattern selection. Choose 1 or 2.")
elif not dim_str.isdigit():
    print("Error: Dimension N must be a positive integer.")
else:
    n = int(dim_str)
    if n < 2 or n > 9:
        print("Error: Dimension N must be between 2 and 9 for aligned single-digit output.")
    else:
        print("\n" + "-" * 68)
        if choice == "1":
            print(f"HOLLOW NUMERIC DIAMOND (N = {n})")
            print("-" * 68)
            # Upper half including middle row
            for i in range(1, n + 1):
                row_str = ""
                # Leading spaces
                for s in range(n - i):
                    row_str = row_str + "  "
                # First number
                row_str = row_str + str(i)
                # Inner hollow gap + second number
                if i > 1:
                    inner_spaces = 2 * i - 3
                    for g in range(inner_spaces):
                        row_str = row_str + "  "
                    row_str = row_str + " " + str(i)
                print(row_str)

            # Lower half
            for i in range(n - 1, 0, -1):
                row_str = ""
                for s in range(n - i):
                    row_str = row_str + "  "
                row_str = row_str + str(i)
                if i > 1:
                    inner_spaces = 2 * i - 3
                    for g in range(inner_spaces):
                        row_str = row_str + "  "
                    row_str = row_str + " " + str(i)
                print(row_str)

        elif choice == "2":
            print(f"SYMMETRIC PALINDROMIC NUMBER DIAMOND (N = {n})")
            print("-" * 68)
            # Upper half including middle row
            for i in range(1, n + 1):
                row_str = ""
                for s in range(n - i):
                    row_str = row_str + "  "
                for inc in range(1, i + 1):
                    row_str = row_str + str(inc) + " "
                for dec in range(i - 1, 0, -1):
                    row_str = row_str + str(dec) + " "
                print(row_str.rstrip())

            # Lower half
            for i in range(n - 1, 0, -1):
                row_str = ""
                for s in range(n - i):
                    row_str = row_str + "  "
                for inc in range(1, i + 1):
                    row_str = row_str + str(inc) + " "
                for dec in range(i - 1, 0, -1):
                    row_str = row_str + str(dec) + " "
                print(row_str.rstrip())

        print("-" * 68)
        print(f"Total rows generated: {2 * n - 1}")
