# Case Study 13: ATM Transaction Sequence Simulation

## 1. Problem Statement
Develop a Python simulation that processes a sequence of ATM deposits and withdrawals, maintains a running account balance, enforces per-transaction and daily withdrawal limits along with minimum balance rules, rejects invalid operations with reasons, and produces a transaction summary report.

---

## 2. Objectives
- Process sequential deposit (`D`) and withdrawal (`W`) transactions stored as tuples.
- Enforce banking constraints: positive amounts, valid transaction types, per-transaction withdrawal limit, daily cumulative withdrawal limit, and minimum balance requirement.
- Track accepted and rejected transactions separately with explicit rejection causes.
- Generate an end-of-session ATM reconciliation summary.

---

## 3. Assumptions
- Per-transaction withdrawal limit: **Rs. 10,000.00**.
- Daily cumulative withdrawal limit: **Rs. 25,000.00**.
- Minimum account balance required after any withdrawal: **Rs. 500.00**.
- Opening balance must be a valid non-negative number (`>= 0`).
- Transaction codes are normalized to uppercase (`D` = Deposit, `W` = Withdrawal); any other code is rejected.

---

## 4. Algorithm
1. **Start** and initialize policy constants (`PER_TXN_WITHDRAWAL_LIMIT = 10000`, `DAILY_WITHDRAWAL_LIMIT = 25000`, `MIN_BALANCE_REQUIRED = 500`).
2. Prompt for input mode (`1` for preset sequence, `2` for custom balance and transactions) and validate opening balance and transaction count.
3. Initialize `daily_withdrawn = 0`, `total_deposited = 0`, `accepted_records = []`, and `rejected_records = []`.
4. Loop through each `(txn_id, txn_type, amount)` tuple:
   1. If `txn_type` is not `"D"` or `"W"`, append to `rejected_records` with reason and continue.
   2. If `amount <= 0`, append to `rejected_records` with reason and continue.
   3. If `txn_type == "D"`, add `amount` to `balance` and `total_deposited`, and log in `accepted_records`.
   4. If `txn_type == "W"`, check per-transaction limit, daily limit, and minimum balance rule sequentially; reject on the first violated rule, otherwise deduct `amount` from `balance` and add to `daily_withdrawn`.
5. Print the final ATM transaction summary report (opening/closing balance, totals, counts, remaining daily limit) and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Read Mode & Opening Balance"]
    B --> C{"Valid Setup?"}
    C -- "No" --> D["Print Setup Error"] --> Z["Stop"]
    C -- "Yes" --> E["Fetch Next Transaction Tuple"]
    E --> F{"Type is D or W and Amount > 0?"}
    F -- "No" --> G["Reject Transaction & Log Reason"] --> K
    F -- "Yes" --> H{"Type == D?"}
    H -- "Yes" --> I["Add to Balance & Total Deposited"] --> K
    H -- "No" --> J{"Within Per-Txn, Daily Limit & Min Balance?"}
    J -- "No" --> G
    J -- "Yes" --> L["Deduct Balance & Update Daily Withdrawn"] --> K
    K{"More Transactions?"}
    K -- "Yes" --> E
    K -- "No" --> M["Print ATM Summary Report"] --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    SET PER_TXN_LIMIT = 10000.0, DAILY_LIMIT = 25000.0, MIN_BAL = 500.0
    READ mode, balance, transactions
    IF setup invalid THEN PRINT error; EXIT ENDIF

    SET opening_balance = balance, daily_withdrawn = 0.0, total_deposited = 0.0
    FOR each (txn_id, txn_type, amount) IN transactions DO
        IF txn_type NOT IN ("D", "W") THEN
            LOG rejected ("Invalid transaction type")
        ELSE IF amount <= 0 THEN
            LOG rejected ("Amount must be > 0")
        ELSE IF txn_type == "D" THEN
            balance = balance + amount
            total_deposited = total_deposited + amount
            LOG accepted
        ELSE
            IF amount > PER_TXN_LIMIT THEN LOG rejected
            ELSE IF daily_withdrawn + amount > DAILY_LIMIT THEN LOG rejected
            ELSE IF balance - amount < MIN_BAL THEN LOG rejected
            ELSE
                balance = balance - amount
                daily_withdrawn = daily_withdrawn + amount
                LOG accepted
            ENDIF
        ENDIF
    ENDFOR
    PRINT summary report
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, floats/strings, relational and logical operators, `if/elif/else`, `for` loops, lists, tuples, and tuple unpacking.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Preset 9-transaction sequence testing limits & invalid ops | Mode `1` (`Opening: 15000`) | 4 accepted (`TXN101,102,104,109`), 5 rejected (`TXN103` limit, `TXN105` negative, `TXN106` invalid type, `TXN107/108` min balance); closing balance `Rs.4500.00` | Matched exactly (`Accepted: 4`, `Rejected: 5`, `Closing: Rs.4500.00`, `Remaining Limit: Rs.7500.00`) | Pass |
| **TC-02** | Custom sequence with min-balance rejection | Mode `2`, `5000`, `3` txns (`D 2500`, `W 6000`, `W 1200`) | `T1` & `T2` accepted (balance `Rs.1500.00`), `T3` rejected (would drop below `Rs.500.00`) | Matched exactly (`Closing: Rs.1500.00`, `Accepted: 2`, `Rejected: 1`) | Pass |
| **TC-03** | Negative opening balance validation | Mode `2`, `-100` | Reject invalid opening balance immediately | Printed `Error: Opening balance must be a non-negative number.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Preset ATM Sequence
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom ATM Sequence
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Opening Balance
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
The ATM simulation enforces multi-layered banking rules deterministically over sequential transaction tuples. Clear rejection diagnostics and balance reconciliation make the state transitions transparent while adhering strictly to basic Python control structures.
