# Case Study 70: Multi-Stage Scholarship Shortlisting

## 1. Problem Statement
Design a Python multi-stage scholarship shortlisting system that filters applicants across academic, attendance, and family-income thresholds, ranks eligible candidates deterministically with multi-level tie-breaking, and selects awardees within a fixed scholarship quota while placing remaining eligible candidates on a waitlist.

---

## 2. Objectives
- Represent applicant profiles as tuples: `(app_id, name, marks_pct, attendance_pct, family_income)`.
- Perform multi-stage eligibility screening (academic -> attendance -> income) and report every unmet criterion for rejected applicants.
- Rank eligible candidates deterministically without using lambdas or external sorting utilities.
- Split ranked eligible applicants into **Awarded** (top `quota`) and **Waitlisted** lists.

---

## 3. Assumptions
- **Eligibility Thresholds:**
  - Stage 1 (Academic): `marks_pct >= 75.0%`
  - Stage 2 (Attendance): `attendance_pct >= 80.0%`
  - Stage 3 (Family Income): `family_income <= Rs. 500,000`
- **Deterministic Ranking Priority:**
  1. Higher `marks_pct`
  2. Lower `family_income` (tie-breaker 1)
  3. Higher `attendance_pct` (tie-breaker 2)
  4. Alphabetical `app_id` (tie-breaker 3)
- Scholarship `quota` is a positive integer; marks and attendance lie in `[0, 100]` and income `>= 0`.

---

## 4. Algorithm
1. **Start** and load `applicants` and `quota` (either sample 8 applicants with `quota = 3`, or validated custom input).
2. **Stage 1–3 Screening:** For each `(app_id, name, marks, attendance, income)` tuple:
   - Collect unmet conditions across Marks, Attendance, and Income into `reasons`.
   - If `len(reasons) == 0`, append to `eligible`; else append to `rejected` and print rejection stages.
3. **Stage 4 Deterministic Sort (Bubble Sort):**
   - Repeatedly compare adjacent tuples in `eligible` using the 4-level priority cascade (`marks` desc -> `income` asc -> `attendance` desc -> `app_id` asc) and swap if out of order.
4. Slice `awarded = eligible[:quota]` and `waitlisted = eligible[quota:]`.
5. Display ranked Awarded and Waitlisted candidates along with summary counts, then **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load Quota & Applicant Tuples"]
    B --> C{"Valid Quota & Ranges?"}
    C -- "No" --> D["Print Input Error"] --> Z["Stop"]
    C -- "Yes" --> E["Stage 1-3 Screening (Marks >= 75, Att >= 80, Inc <= 500000)"]
    E --> F{"All 3 Stages Passed?"}
    F -- "Yes" --> G["Add to Eligible List"]
    F -- "No" --> H["Record Unmet Stages in Rejected List"]
    G --> I{"More Applicants?"}
    H --> I
    I -- "Yes" --> E
    I -- "No" --> J["Nested Loop Sort Eligible Pool (Marks -> Income -> Att -> ID)"]
    J --> K["Slice Top Quota as Awarded & Remainder as Waitlisted"]
    K --> L["Print Final Shortlist & Summary"] --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    SET MIN_MARKS = 75.0, MIN_ATT = 80.0, MAX_INC = 500000.0
    LOAD quota, applicants list of (app_id, name, marks, att, income)

    SET eligible = [], rejected = []
    FOR each app IN applicants DO
        UNPACK (app_id, name, marks, att, income)
        CHECK marks >= MIN_MARKS, att >= MIN_ATT, income <= MAX_INC
        IF all pass THEN APPEND app TO eligible ELSE APPEND rejection reasons TO rejected ENDIF
    ENDFOR

    // Deterministic Bubble Sort on eligible
    FOR i = 0 TO LEN(eligible) - 1 DO
        FOR j = 0 TO LEN(eligible) - i - 2 DO
            IF eligible[j] ranks lower than eligible[j+1] (Marks desc, Inc asc, Att desc, ID asc) THEN
                SWAP eligible[j], eligible[j+1]
            ENDIF
        ENDFOR
    ENDFOR

    SET awarded = eligible[:quota], waitlisted = eligible[quota:]
    PRINT awarded, waitlisted, and summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, floats/strings, lists, list slicing, tuples, tuple unpacking, conditionals, and nested `for` loops (manual sort without `lambda` or `key=`).

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 8 applicants (`Quota = 3`) with 3-way `91.5%` tie | Mode `1` | 3 rejected (Stages 1, 2, 3); Rank 1 `Gaurav` (250k, 94% att), Rank 2 `Bhavna` (250k, 88% att), Rank 3 `Aarav` (320k); `Farah` & `Harini` waitlisted | Matched exactly (`Awarded: 3`, `Waitlisted: 2`, tie broken strictly by income then attendance) | Pass |
| **TC-02** | Custom 2-applicant tie-break (`Quota = 1`) | Mode `2`, `Quota=1`, `Meera (90%, 85%, 400k)`, `Vikram (90%, 88%, 250k)` | `Vikram` Rank 1 (Awarded due to lower income); `Meera` Rank 2 (Waitlisted) | Matched exactly (`Awarded: [A2] Vikram`, `Waitlisted: [A1] Meera`) | Pass |
| **TC-03** | Invalid marks percentage (`110%`) validation | Mode `2`, `Quota=2`, `Marks=110` | Reject out-of-range marks (`> 100`) | Printed `Error: Marks/Attendance must be 0-100 and income >= 0.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample 8-Applicant Shortlisting
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom Tie-Breaking Verification
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Marks Validation
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Combining sequential multi-stage filtering with deterministic manual tuple sorting provides a transparent, fair scholarship shortlisting pipeline that respects quota limits and handles complex ties reliably.
