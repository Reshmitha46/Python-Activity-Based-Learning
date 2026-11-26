# Case Study 35: Text Compression Using Character Runs

## 1. Problem Statement
Implement a Python Run-Length Encoding (RLE) compressor that encodes strings by grouping consecutive repeated characters, compares original and encoded lengths, and explicitly identifies when compression is beneficial, neutral, or not beneficial.

---

## 2. Objectives
- Group consecutive identical characters into `(character, count)` run tuples.
- Construct the run-length encoded representation (`<char><count>`).
- Compare `len(original)` against `len(encoded)` and calculate net space saved percentage.
- Clearly classify cases where RLE expands the string rather than compressing it.

---

## 3. Assumptions
- Input strings are non-empty; empty strings are rejected with an error message.
- Every character run (including single-character runs of length `1`) is encoded as `<char><count>` so expansion on non-repeating strings (e.g., `ABCDEF` -> `A1B1C1D1E1F1`) is accurately demonstrated.
- **Verdict Criteria:**
  - `encoded_len < original_len`: **BENEFICIAL** (use encoded string)
  - `encoded_len == original_len`: **NEUTRAL** (no space saved)
  - `encoded_len > original_len`: **NOT BENEFICIAL** (keep original string)

---

## 4. Algorithm
1. **Start** and select input mode (`1` for preset test strings, `2` for a custom string).
2. If custom mode and input string is empty, print an error and exit.
3. For each string `raw_str`:
   1. Initialize `runs = []`, `current_char = raw_str[0]`, `run_count = 1`.
   2. Loop `i` from `1` to `len(raw_str) - 1`:
      - If `raw_str[i] == current_char`, increment `run_count`.
      - Else append `(current_char, run_count)` to `runs`, reset `current_char = raw_str[i]` and `run_count = 1`.
   3. Append the final `(current_char, run_count)` tuple to `runs`.
   4. Build `encoded_str` by unpacking each `(ch, cnt)` tuple and concatenating `ch + str(cnt)`.
   5. Compute `diff = orig_len - enc_len` and `saving_pct = (diff / orig_len) * 100`.
   6. Classify verdict as Beneficial, Neutral, or Not Beneficial and display results.
4. Print compression summary counts and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Select Mode (1: Sample Strings, 2: Custom String)"]
    B --> C{"Non-Empty Input?"}
    C -- "No" --> D["Print Error"] --> Z["Stop"]
    C -- "Yes" --> E["Initialize current_char = s[0], run_count = 1"]
    E --> F["Loop Over Remaining Characters"]
    F --> G{"s[i] == current_char?"}
    G -- "Yes" --> H["Increment run_count"] --> F
    G -- "No" --> I["Append (current_char, run_count) & Reset"] --> F
    F -- "End of String" --> J["Append Final Run Tuple & Build Encoded String"]
    J --> K{"Compare Encoded vs Original Length"}
    K -- "Encoded < Original" --> L["Verdict: BENEFICIAL"]
    K -- "Encoded == Original" --> M["Verdict: NEUTRAL"]
    K -- "Encoded > Original" --> N["Verdict: NOT BENEFICIAL"]
    L --> O["Print Summary Report"] --> Z
    M --> O
    N --> O
```

---

## 6. Pseudocode

```text
BEGIN
    LOAD test_strings (validate non-empty)
    SET beneficial_count = 0, not_beneficial_count = 0

    FOR each raw_str IN test_strings DO
        SET runs = [], current_char = raw_str[0], run_count = 1
        FOR i = 1 TO LEN(raw_str) - 1 DO
            IF raw_str[i] == current_char THEN
                run_count = run_count + 1
            ELSE
                APPEND (current_char, run_count) TO runs
                current_char = raw_str[i]; run_count = 1
            ENDIF
        ENDFOR
        APPEND (current_char, run_count) TO runs

        SET encoded_str = ""
        FOR each (ch, cnt) IN runs DO
            encoded_str = encoded_str + ch + STR(cnt)
        ENDFOR

        COMPARE LEN(encoded_str) WITH LEN(raw_str)
        CLASSIFY as BENEFICIAL, NEUTRAL, or NOT BENEFICIAL
    ENDFOR
    PRINT compression summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, strings, indexing, loops, conditionals, lists, tuples, and tuple unpacking.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample batch covering beneficial, neutral, and expanding cases | Mode `1` | `AAAAABBBCCCCDDDDDD` -> `A5B3C4D6` (`+55.56%`, Beneficial); `AABBCC` -> `A2B2C2` (`0.00%`, Neutral); `ABCDEF` -> `A1B1C1D1E1F1` (`-100.00%`, Not Beneficial) | Matched exactly (`Beneficial: 2, Non-Beneficial/Neutral: 3`) | Pass |
| **TC-02** | Custom repetitive string | Mode `2`, `MMMMNNNNNNPPPPPPQQ` | Encodes to `M4N6P6Q2` (`18 -> 8` chars, `+55.56%` saved, Beneficial) | Matched exactly (`M4N6P6Q2`, `Beneficial`) | Pass |
| **TC-03** | Custom non-beneficial unique-char string | Mode `2`, `ABCDEF` | Encodes to `A1B1C1D1E1F1` (`6 -> 12` chars, `-100.00%`, Not Beneficial) | Matched exactly (`Not Beneficial (Keep Original)`) | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample Compression Batch
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom Repetitive String
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Non-Beneficial String
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Run-Length Encoding achieves substantial compression on strings with long consecutive character runs (over 55–64% savings in tested cases), while length verification cleanly prevents data expansion on low-repetition inputs.
