# Case Study 42: Student Marks Matrix Analysis

## 1. Problem Statement
Develop a Python program that analyses a 2D matrix of student marks stored as nested lists, computes row-wise (student) and column-wise (subject) statistics, identifies top performers including ties, and flags subjects with low average performance.

---

## 2. Objectives
- Store and validate student marks in a nested list (`students x subjects`).
- Calculate row-wise metrics (total, average, min, max, pass/fail) using nested loops.
- Calculate column-wise metrics (subject average, min, max, pass count).
- Identify all top-performing students (including tied scores) and flag subjects averaging below threshold.

---

## 3. Assumptions
- Each mark must be an integer between `0` and `100` inclusive.
- Individual subject passing mark is **40**; a student passes overall only if all subject marks are `>= 40`.
- A subject is flagged as **LOW AVERAGE** if its class mean is `< 60.0`.
- All rows in `marks_matrix` have uniform length matching `len(subjects)`.

---

## 4. Algorithm
1. **Start** and select input mode (`1` for sample 5x5 matrix, `2` for custom matrix).
2. Read and validate student count, subject count, subject names, student names, and marks (`0 <= mark <= 100`).
3. **Row-Wise Pass:** For each student row `i`:
   - Traverse columns `j` to compute `row_total`, `row_min`, `row_max`, and `passed_all`.
   - Compute `row_avg = row_total / num_subjects`.
   - Update `top_total` and `top_performers` (resetting on strictly higher total, appending on ties).
4. **Column-Wise Pass:** For each subject column `j`:
   - Traverse rows `i` to compute `col_total`, `col_min`, `col_max`, and `pass_count`.
   - Compute `col_avg = col_total / num_students`; if `col_avg < 60.0`, append `(subjects[j], col_avg)` to `low_avg_subjects`.
5. Display top performer(s) and flagged low-average subjects, then **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load Sample or Custom Marks Matrix"]
    B --> C{"All Marks in 0..100 & Valid Dimensions?"}
    C -- "No" --> D["Print Validation Error"] --> Z["Stop"]
    C -- "Yes" --> E["Nested Loop Row-Wise: Compute Student Totals, Avg, Min, Max & Top Performers"]
    E --> F["Nested Loop Column-Wise: Compute Subject Avg, Min, Max & Pass Count"]
    F --> G{"Subject Avg < 60.0?"}
    G -- "Yes" --> H["Flag Low Average Subject"] --> I
    G -- "No" --> I["Print Matrix Analysis Highlights"]
    I --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    SET PASS_MARK = 40, LOW_AVG_THRESHOLD = 60.0
    LOAD subjects, students, marks_matrix
    VALIDATE dimensions and 0 <= mark <= 100

    SET top_total = -1, top_performers = []
    FOR i = 0 TO LEN(students) - 1 DO
        COMPUTE row_total, row_min, row_max, passed_all across marks_matrix[i]
        row_avg = row_total / LEN(subjects)
        IF row_total > top_total THEN
            top_total = row_total; top_performers = [(students[i], row_total, row_avg)]
        ELSE IF row_total == top_total THEN
            APPEND (students[i], row_total, row_avg) TO top_performers
        ENDIF
    ENDFOR

    FOR j = 0 TO LEN(subjects) - 1 DO
        COMPUTE col_total, col_min, col_max, pass_count across all students i
        col_avg = col_total / LEN(students)
        IF col_avg < LOW_AVG_THRESHOLD THEN
            APPEND (subjects[j], col_avg) TO low_avg_subjects
        ENDIF
    ENDFOR
    PRINT top_performers and low_avg_subjects
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, lists, nested lists, nested `for` loops, conditionals, tuples, and tuple unpacking.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 5x5 matrix with tied top performers & weak subject | Mode `1` | Bhavna & Diya tied at `422` (`84.40` avg); Eshan `FAIL`; Physics flagged `LOW AVERAGE` (`51.60`) | Matched exactly (both Bhavna and Diya listed as top performers; Physics `51.60` flagged) | Pass |
| **TC-02** | Custom 2x3 matrix | Mode `2`, 2 students (`Ananya`, `Rohan`), 3 subjects (`Math`, `Python`, `Physics`) | Ananya top performer (`225`, `75.00`); Physics flagged `LOW AVERAGE` (`47.50`) | Matched exactly (`Ananya: 225`, `Physics: 47.50 LOW AVERAGE`) | Pass |
| **TC-03** | Out-of-range mark validation (`105`) | Mode `2`, `1` student, mark `105` | Reject invalid mark above 100 | Printed `Error: Invalid mark '105'. Marks must be integers from 0 to 100.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample 5x5 Student Marks Matrix
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom 2x3 Matrix
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Out-of-Range Mark Validation
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Nested list traversal provides a structured way to analyze two-dimensional academic datasets, revealing both individual excellence (with tie handling) and subject-level bottlenecks.
