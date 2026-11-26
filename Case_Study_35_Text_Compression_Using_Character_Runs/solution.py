# Case Study 35: Text Compression Using Character Runs
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists, Tuples, Unpacking

print("=" * 68)
print("       CASE STUDY 35: TEXT COMPRESSION USING CHARACTER RUNS")
print("=" * 68)

print("Select Input Mode:")
print("1. Run Sample Strings (Beneficial, Neutral, and Non-Beneficial Cases)")
print("2. Enter Custom String to Compress")
mode = input("Enter choice (1 or 2): ").strip()

test_strings = []

if mode == "1":
    test_strings = [
        "AAAAABBBCCCCDDDDDD",
        "WWWWWWWWWWWWBWWWWWWWWWWWWBBB",
        "AABBCC",
        "ABCDEF",
        "XXYZZZ"
    ]
elif mode == "2":
    user_text = input("Enter string to compress: ")
    if len(user_text) == 0:
        print("Error: Cannot compress an empty string.")
    else:
        test_strings.append(user_text)
else:
    print("Invalid mode selected.")

if len(test_strings) > 0:
    print("\n" + "-" * 68)
    print("RUN-LENGTH ENCODING ANALYSIS")
    print("-" * 68)

    beneficial_count = 0
    not_beneficial_count = 0

    for idx in range(len(test_strings)):
        raw_str = test_strings[idx]
        runs = []

        current_char = raw_str[0]
        run_count = 1

        for i in range(1, len(raw_str)):
            if raw_str[i] == current_char:
                run_count = run_count + 1
            else:
                runs.append((current_char, run_count))
                current_char = raw_str[i]
                run_count = 1
        runs.append((current_char, run_count))

        encoded_str = ""
        for run in runs:
            ch, cnt = run
            encoded_str = encoded_str + ch + str(cnt)

        orig_len = len(raw_str)
        enc_len = len(encoded_str)
        diff = orig_len - enc_len
        saving_pct = round((diff / orig_len) * 100, 2)

        if enc_len < orig_len:
            verdict = "BENEFICIAL (Use Encoded)"
            beneficial_count = beneficial_count + 1
        elif enc_len == orig_len:
            verdict = "NEUTRAL (No Space Saved)"
            not_beneficial_count = not_beneficial_count + 1
        else:
            verdict = "NOT BENEFICIAL (Keep Original)"
            not_beneficial_count = not_beneficial_count + 1

        print(f"\n[Case {idx + 1}]")
        print(f"  Original String : {raw_str}")
        print(f"  Character Runs  : {runs}")
        print(f"  Encoded String  : {encoded_str}")
        print(f"  Original Length : {orig_len} | Encoded Length: {enc_len}")
        print(f"  Net Change      : {diff:+d} chars ({saving_pct:+.2f}% space saved)")
        print(f"  Verdict         : {verdict}")

    print("\n" + "=" * 68)
    print("COMPRESSION SUMMARY")
    print("=" * 68)
    print(f"Total Strings Analysed : {len(test_strings)}")
    print(f"Beneficial Cases       : {beneficial_count}")
    print(f"Non-Beneficial/Neutral : {not_beneficial_count}")
