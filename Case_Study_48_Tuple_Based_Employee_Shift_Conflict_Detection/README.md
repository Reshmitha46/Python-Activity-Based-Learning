# Case Study 48: Tuple-Based Employee Shift Conflict Detection

## 1. Problem Statement
Design a Python system that stores employee shift assignments as immutable tuples, validates time intervals, compares shifts pairwise to detect overlapping schedules on the same day for the same employee, and distinguishes conflicted employees from conflict-free employees.

---

## 2. Objectives
- Represent employee shifts cleanly as tuples: `(emp_id, emp_name, day, start_hhmm, end_hhmm)`.
- Validate `HHMM` timestamps (`0000–2359`, minutes `< 60`, `start < end`).
- Detect overlapping intervals (`start1 < end2 and start2 < end1`) while permitting adjacent back-to-back shifts.
- Compute overlap duration in minutes and list conflicted vs. conflict-free employees.

---

## 3. Assumptions
- Each shift is represented in 24-hour `HHMM` integer format (e.g., `900` = `09:00`, `1630` = `16:30`) within a single calendar day.
- Two shifts overlap if and only if they belong to the same `emp_id`, occur on the same `day`, and share positive time overlap (`start1 < end2 and start2 < end1`).
- Back-to-back shifts sharing only an endpoint (e.g., `0800–1200` and `1200–1600`) are **valid** and not flagged as conflicts.

---

## 4. Algorithm
1. **Start** and load shift tuples via sample preset (`1`) or custom input (`2`).
2. Validate each shift tuple `(e_id, e_name, day, st, en)`:
   - Extract hours (`// 100`) and minutes (`% 100`).
   - Verify `0 <= st, en <= 2359`, `st_min < 60`, `en_min < 60`, `st < en`, and non-empty metadata.
   - Convert valid shifts to minutes since midnight and store in `valid_shifts`; log invalid ones in `invalid_shifts`.
3. Build a unique list `all_employees` of `(emp_id, emp_name)` tuples.
4. Run nested pairwise comparison `(i, j)` with `j > i` over `valid_shifts`:
   - If `id1 == id2` and `day1 == day2` and `st1_m < en2_m and st2_m < en1_m`:
     - Compute `overlap_mins = min(en1_m, en2_m) - max(st1_m, st2_m)`.
     - Append conflict record and add `(id1, name1)` to `conflicted_employees`.
5. Derive `conflict_free` employees by filtering `all_employees` not in `conflicted_employees`.
6. Print detected overlaps and summary audit report, then **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load Shift Tuples"]
    B --> C["Validate Each Shift (HHMM, Minutes < 60, Start < End)"]
    C --> D["Convert Valid Times to Minutes Since Midnight"]
    D --> E["Pairwise Nested Loop Over Valid Shifts (i < j)"]
    E --> F{"Same emp_id, Same Day & st1 < en2 and st2 < en1?"}
    F -- "Yes" --> G["Compute Overlap Minutes & Record Conflict"]
    F -- "No" --> H["Continue Pairwise Scan"]
    G --> H
    H --> I{"More Pairs?"}
    I -- "Yes" --> E
    I -- "No" --> J["Classify Conflicted vs Conflict-Free Employees & Print Audit"] --> Z["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    LOAD shifts list of (emp_id, emp_name, day, start_hhmm, end_hhmm)
    FOR each shift IN shifts DO
        UNPACK (e_id, e_name, day, st, en)
        IF valid HHMM AND st < en THEN
            CONVERT st, en TO minutes_since_midnight
            APPEND validated tuple TO valid_shifts
        ELSE
            APPEND shift TO invalid_shifts
        ENDIF
    ENDFOR

    FOR i = 0 TO LEN(valid_shifts) - 1 DO
        FOR j = i + 1 TO LEN(valid_shifts) - 1 DO
            IF id1 == id2 AND day1 == day2 AND st1_m < en2_m AND st2_m < en1_m THEN
                overlap = MIN(en1_m, en2_m) - MAX(st1_m, st2_m)
                APPEND conflict tuple TO conflicts
            ENDIF
        ENDFOR
    ENDFOR
    COMPUTE conflicted and conflict-free employee lists
    PRINT shift audit summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, integers/strings, tuples, tuple unpacking, membership checks, nested loops, conditionals, and lists.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 9-shift schedule with overlaps & adjacent shifts | Mode `1` | 3 conflicts (`E101` Mon 30m, `E103` Wed 180m & 30m); `E102` adjacent `0800-1200`/`1200-1600` conflict-free | Matched exactly (`Conflicts: 3`, Conflicted: `E101, E103`, Free: `E102, E104`) | Pass |
| **TC-02** | Custom adjacent non-conflicting shifts (`0900-1300`, `1300-1700`) | Mode `2`, `2` shifts for `E201 Kavya` on `Fri` | `0` conflicts; `Kavya` classified conflict-free | Matched exactly (`Total Conflicts Found: 0`, `Conflict-Free: [('E201', 'Kavya')]`) | Pass |
| **TC-03** | Invalid timestamp (`1475`, minutes = `75`) | Mode `2`, `1` shift (`1475` to `1600`) | Flag shift as invalid (`minutes >= 60`) | Printed `INVALID SHIFT : ('E202', 'Ravi', 'Mon', 1475, 1600)` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample Multi-Employee Schedule
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Back-to-Back Non-Conflicting Shifts
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Shift Timestamp (1475)
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Representing shifts as immutable tuples and converting `HHMM` timestamps to integer minutes makes pairwise interval overlap detection exact, clean, and immune to adjacent boundary false positives.
