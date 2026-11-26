# Case Study 58: Library Borrowing and Fine Reconciliation

## 1. Problem Statement
Build a Python library auditing utility using tuples for book catalog entries and borrowing records to compute tiered overdue fines, flag unknown book references, and reconcile physical book availability against unreturned issues.

---

## 2. Objectives
- Store catalog inventory as `(book_id, title, total_copies)` tuples and borrowing transactions as `(record_id, book_id, member_name, allowed_days, actual_days, returned_flag)` tuples.
- Calculate progressive overdue fines across three delay tiers.
- Identify invalid/unknown book IDs in borrowing logs.
- Reconcile remaining available copies per title and detect over-issued inventory discrepancies.

---

## 3. Assumptions
- Progressive overdue fine slabs (applied to `delay = max(0, actual_days - allowed_days)`):
  - Days `1 – 5` overdue: **Rs. 5 / day**
  - Days `6 – 10` overdue: **Rs. 10 / day**
  - Days `> 10` overdue: **Rs. 20 / day**
- Unreturned records (`returned_flag == "N"`) reduce available copies of the corresponding book.
- If `unreturned_count > total_copies`, the book is flagged with an inventory discrepancy (`Available < 0`).

---

## 4. Algorithm
1. **Start** and load `catalog` and `borrow_records` (either preset dataset or custom user input).
2. For each borrowing tuple `(rec_id, b_id, member, allowed, actual, ret_flag)`:
   1. Verify `b_id` exists in `catalog`; if absent, log in `unknown_book_records` and continue.
   2. Compute `delay = max(0, actual - allowed)`.
   3. Calculate tiered `fine` (`>10` at Rs.20, `6–10` at Rs.10, `1–5` at Rs.5) and accumulate `total_fines`.
   4. If `delay > 0`, append to `overdue_records`.
3. For each book tuple `(cat_id, cat_title, total_copies)` in `catalog`:
   - Count matching records where `ret_flag == "N"`.
   - Compute `available = total_copies - unreturned_count`.
   - Flag `DISCREPANCY (Over-issued!)` if `available < 0`, `Out of Stock` if `available == 0`, else `OK`.
4. Print the library reconciliation summary and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load Catalog & Borrowing Tuples"]
    B --> C{"Valid Input?"}
    C -- "No" --> D["Print Input Error"] --> Z["Stop"]
    C -- "Yes" --> E["Loop Over Borrowing Records"]
    E --> F{"Book ID Exists in Catalog?"}
    F -- "No" --> G["Log Unknown Book Record"] --> E
    F -- "Yes" --> H["Compute Delay & Progressive Fine"]
    H --> I["Track Overdue & Total Fines"] --> E
    E -- "Done" --> J["Loop Over Catalog Books"]
    J --> K["Count Unreturned Issues & Compute Available = Total - Issued"]
    K --> L{"Available < 0?"}
    L -- "Yes" --> M["Flag Inventory Discrepancy"] --> N
    L -- "No" --> N["Print Final Library Reconciliation Summary"] --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    LOAD catalog tuples (book_id, title, total_copies)
    LOAD borrow_records tuples (rec_id, book_id, member, allowed, actual, ret_flag)

    SET total_fines = 0
    FOR each (rec_id, b_id, member, allowed, actual, ret_flag) IN borrow_records DO
        IF b_id NOT IN catalog THEN
            APPEND rec TO unknown_book_records; CONTINUE
        ENDIF
        delay = MAX(0, actual - allowed)
        COMPUTE fine using slabs (5/day for 1-5, 10/day for 6-10, 20/day for >10)
        total_fines = total_fines + fine
        IF delay > 0 THEN APPEND TO overdue_records ENDIF
    ENDFOR

    FOR each (cat_id, cat_title, total_copies) IN catalog DO
        COUNT unreturned_count where b_id == cat_id AND ret_flag == "N"
        available = total_copies - unreturned_count
        IF available < 0 THEN FLAG discrepancy ENDIF
    ENDFOR
    PRINT reconciliation summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, integers, strings, tuples, tuple unpacking, lists, nested loops, and conditional statements.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 4-book catalog & 8 borrowing records | Mode `1` | 6 overdue records, total fines `Rs.350`, `BK102` Out of Stock (`0`), `BK104` Discrepancy (`Available: -1`) | Matched exactly (`Overdue: 6, Fines: Rs.350, Discrepancies: 1`) | Pass |
| **TC-02** | Custom catalog with unknown book & 12-day delay | Mode `2`, `BK500 (2 copies)`, `R1 (BK500, 10/22/N)`, `R2 (BK999)` | `R1` fine = `5*5 + 5*10 + 2*20 = Rs.115`, `BK500` Available `1`; `R2` flagged invalid book ID | Matched exactly (`Fines: Rs.115, Unknown: 1, BK500 Available: 1`) | Pass |
| **TC-03** | Zero catalog size validation | Mode `2`, `0` books | Reject invalid catalog count | Printed `Error: Book count must be a positive integer.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample Library Audit
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom Catalog & Fine Calculation
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Catalog Count Validation
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Using structured tuples for library records enables simultaneous financial fine auditing and physical stock reconciliation, cleanly catching over-issued titles and invalid book references.
