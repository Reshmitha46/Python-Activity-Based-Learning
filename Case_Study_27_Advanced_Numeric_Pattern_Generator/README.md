# Case Study 27: Advanced Numeric Pattern Generator

## 1. Problem Statement
Create a Python program to generate either a hollow numeric diamond or a symmetric palindromic number diamond based on user-selected pattern type and dimension, validating invalid dimensions and producing precisely aligned console output.

---

## 2. Objectives
- Support two distinct geometric numerical patterns using nested loops.
- Enforce strict dimension validation so numeric output maintains uniform alignment.
- Compute leading spaces, interior hollow spacing, and ascending/descending number runs programmatically.

---

## 3. Assumptions
- Pattern choices are `1` (Hollow Numeric Diamond) and `2` (Symmetric Palindromic Number Diamond).
- Dimension `N` must be a positive integer in the range `2 <= N <= 9` so every printed value is single-digit and column alignment stays exact.
- Total rows generated for a valid dimension `N` equals `2 * N - 1`.

---

## 4. Algorithm
1. **Start** and display the two pattern options.
2. Read `choice` and dimension string `dim_str`.
3. Validate `choice` is `"1"` or `"2"`, `dim_str` is numeric (`.isdigit()`), and `2 <= int(dim_str) <= 9`; if invalid, print an error and exit.
4. Set `n = int(dim_str)`.
5. If `choice == "1"` (Hollow Numeric Diamond):
   - Loop `i` from `1` to `n` (upper half) and then `n - 1` down to `1` (lower half):
     - Add `n - i` double-spaces for leading padding.
     - Append `str(i)`.
     - If `i > 1`, add `2 * i - 3` double-spaces plus `" "` and a second `str(i)`.
     - Print the constructed row.
6. If `choice == "2"` (Symmetric Palindromic Number Diamond):
   - Loop `i` from `1` to `n` and `n - 1` down to `1`:
     - Add `n - i` double-spaces for leading padding.
     - Append ascending digits `1` to `i` separated by spaces.
     - Append descending digits `i - 1` down to `1` separated by spaces.
     - Print the stripped row.
7. Display total rows generated (`2 * n - 1`) and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Read Pattern Choice & Dimension N"]
    B --> C{"Valid Choice (1/2) & Integer 2 <= N <= 9?"}
    C -- "No" --> D["Display Validation Error"] --> Z["Stop"]
    C -- "Yes" --> E{"Choice == 1?"}
    E -- "Yes" --> F["Nested Loops: Print Hollow Diamond Upper & Lower Halves"]
    E -- "No" --> G["Nested Loops: Print Palindromic Diamond Upper & Lower Halves"]
    F --> H["Print Total Rows (2N - 1)"]
    G --> H
    H --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    DISPLAY pattern menu
    READ choice, dim_str
    IF choice NOT IN ("1", "2") OR NOT dim_str.ISDIGIT() THEN
        PRINT error; EXIT
    ENDIF
    SET n = INT(dim_str)
    IF n < 2 OR n > 9 THEN PRINT error; EXIT ENDIF

    IF choice == "1" THEN
        FOR i = 1 TO n AND THEN n-1 DOWNTO 1 DO
            row = ("  " * (n - i)) + STR(i)
            IF i > 1 THEN row = row + ("  " * (2*i - 3)) + " " + STR(i) ENDIF
            PRINT row
        ENDFOR
    ELSE
        FOR i = 1 TO n AND THEN n-1 DOWNTO 1 DO
            row = "  " * (n - i)
            APPEND ascending 1..i and descending (i-1)..1 with spaces
            PRINT row
        ENDFOR
    ENDIF
    PRINT "Total rows generated:", (2 * n - 1)
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, integers, strings, conditionals, nested `for` loops, and string concatenation.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Hollow Numeric Diamond (`N = 5`) | Choice `1`, Dimension `5` | 9-row perfectly aligned hollow diamond (`1` at tips, `5 ... 5` at equator) | Generated exact 9-row hollow diamond with symmetric spacing | Pass |
| **TC-02** | Symmetric Palindromic Diamond (`N = 4`) | Choice `2`, Dimension `4` | 7-row palindromic diamond peaking at `1 2 3 4 3 2 1` | Generated exact 7-row palindromic diamond | Pass |
| **TC-03** | Out-of-range dimension validation (`N = 12`) | Choice `1`, Dimension `12` | Reject input and display dimension range error | Printed `Error: Dimension N must be between 2 and 9 for aligned single-digit output.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Hollow Numeric Diamond (N = 5)
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Symmetric Palindromic Number Diamond (N = 4)
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Dimension Validation (N = 12)
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Using nested loops and calculated spacing formulas, the program produces crisp, symmetrical numeric patterns while guarding against malformed or unalignable dimensions.
