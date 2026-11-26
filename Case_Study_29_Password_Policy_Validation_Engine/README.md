# Case Study 29: Password Policy Validation Engine

## 1. Problem Statement
Build a Python password validation engine that checks password strings against minimum length, whitespace prohibition, character-category diversity, consecutive repetition limits, and prohibited-substring rules, explaining every failed condition clearly.

---

## 2. Objectives
- Evaluate multiple passwords in a single run against an enterprise-style security policy.
- Inspect every character using string operations to verify uppercase, lowercase, digit, special-character, and no-space rules.
- Detect consecutive triple character repetitions and case-insensitive banned substrings.
- Report every violated rule per password rather than stopping at the first error.

---

## 3. Assumptions
- Minimum required length is **8** characters; spaces (`" "`) are forbidden.
- Required character categories: at least one uppercase (`A-Z`), one lowercase (`a-z`), one digit (`0-9`), and one special character from `!@#$%^&*()-_=+[]{};:,.<>?/`.
- Consecutive repetition of **3 or more** identical characters (e.g., `aaa`, `999`) violates the repetition rule.
- Prohibited substrings (case-insensitive): `password`, `1234`, `admin`, `qwerty`, `letmein`, `user`.

---

## 4. Algorithm
1. **Start** and select input mode (`1` for sample password batch, `2` for custom passwords).
2. Populate the `passwords` list and validate positive batch size if in custom mode.
3. For each password string `pwd` in `passwords`:
   1. Initialize an empty `failures` list and boolean category flags (`has_space`, `has_upper`, `has_lower`, `has_digit`, `has_special`).
   2. Check `len(pwd) < 8`; if true, append length failure message.
   3. Loop through each character `ch` in `pwd` to update category flags and `has_space`.
   4. Append messages to `failures` for spaces or any missing character category.
   5. Loop `i` from `0` to `len(pwd) - 3` checking if `pwd[i] == pwd[i+1] == pwd[i+2]`; if true, append repetition failure.
   6. Convert `pwd` to lowercase and check membership of each prohibited substring; if found, append banned-substring failure.
   7. Print `PASS` if `len(failures) == 0`, else print `FAIL` along with every failure explanation.
4. Print summary counts (`Total Evaluated`, `Passed`, `Failed`) and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load Sample or Custom Password List"]
    B --> C{"List Non-Empty?"}
    C -- "No" --> D["Print Error"] --> Z["Stop"]
    C -- "Yes" --> E["Pick Next Password"]
    E --> F["Check Length >= 8 & Scan Characters"]
    F --> G["Check Missing Upper/Lower/Digit/Special/Spaces"]
    G --> H["Check 3+ Consecutive Repeated Chars"]
    H --> I["Check Prohibited Substrings (Lowercase)"]
    I --> J{"Failures List Empty?"}
    J -- "Yes" --> K["Mark PASS & Increment Passed Count"]
    J -- "No" --> L["Mark FAIL, Print All Violations & Increment Failed Count"]
    K --> M{"More Passwords?"}
    L --> M
    M -- "Yes" --> E
    M -- "No" --> N["Print Validation Summary"] --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    SET PROHIBITED = ["password", "1234", "admin", "qwerty", "letmein", "user"]
    LOAD passwords list
    SET passed = 0, failed = 0

    FOR each pwd IN passwords DO
        SET failures = []
        IF LEN(pwd) < 8 THEN APPEND length error TO failures ENDIF
        SCAN chars of pwd -> has_space, has_upper, has_lower, has_digit, has_special
        IF has_space THEN APPEND space error TO failures ENDIF
        APPEND errors for any missing character category TO failures

        FOR i = 0 TO LEN(pwd) - 3 DO
            IF pwd[i] == pwd[i+1] AND pwd[i+1] == pwd[i+2] THEN
                APPEND repetition error TO failures; BREAK
            ENDIF
        ENDFOR

        FOR each sub IN PROHIBITED DO
            IF sub IN LOWER(pwd) THEN RECORD sub ENDIF
        ENDFOR
        IF banned found THEN APPEND prohibited substring error TO failures ENDIF

        IF LEN(failures) == 0 THEN
            passed = passed + 1; PRINT PASS
        ELSE
            failed = failed + 1; PRINT FAIL and all failures
        ENDIF
    ENDFOR
    PRINT summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, strings, string methods (`.isupper()`, `.islower()`, `.isdigit()`, `.lower()`), membership checks, conditionals, loops, and lists.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 7-password security audit | Mode `1` | 2 PASS (`Campus@2026`, `Pyth0n#Lab9`), 5 FAIL explaining all violated rules (`pass123`, `Admin@9999`, `aaaBB11!`, `NoSpecial123`, `Valid Pass@1`) | Matched exactly (`Total: 7, Passed: 2, Failed: 5`) with all rule reasons printed | Pass |
| **TC-02** | Custom mixed pair (`Secure#2026`, `weak111`) | Mode `2`, `2` passwords | `Secure#2026` PASS; `weak111` FAIL with 4 violations (length, uppercase, special, triple `'1'`) | Matched exactly (`Passed: 1, Failed: 1`, 4 violations listed for `weak111`) | Pass |
| **TC-03** | Zero password batch validation | Mode `2`, `0` | Reject invalid batch count | Printed `Error: Count must be a positive integer.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample Password Batch
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom Passwords Validation
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Batch Size
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
The Password Policy Validation Engine evaluates multiple security dimensions in a single pass per password, accumulating all rule failures into a list so users receive complete, actionable feedback.
