# Case Study 02: Progressive Electricity Billing

## 1. Problem Statement
Design and implement a Python program to calculate household electricity bills using progressive consumption slabs, fixed meter charges, high-usage surcharges, and low-usage/timely-payment rebates. Compare bills across multiple months and automatically flag unusual month-over-month increases.

---

## 2. Objectives
- Compute accurate tiered electricity charges across four progressive kWh slabs.
- Apply fixed monthly meter charges, peak-consumption surcharges, green rebates, and timely-payment rebates.
- Validate monthly consumption inputs and reject invalid negative values without halting valid months.
- Compare consecutive monthly bills to detect unusual consumption or cost spikes and generate a summary report.

---

## 3. Assumptions
- Fixed meter charge is **Rs. 100.00** per month.
- Progressive energy tariff slabs:
  - `0 – 100` units: **Rs. 3.00 / unit**
  - `101 – 200` units: **Rs. 4.50 / unit**
  - `201 – 400` units: **Rs. 6.50 / unit**
  - `> 400` units: **Rs. 8.00 / unit**
- **Surcharge:** 10% of energy charge when consumption exceeds `350` units.
- **Rebates:** 5% green rebate on energy charge for consumption `<= 100` units, plus Rs. 50.00 rebate when paid on time (`Y`). Net bill never drops below the Rs. 100.00 fixed charge.
- **Unusual Increase Rule:** Flagged when the month-over-month bill increases by `> 25%` **or** unit consumption increases by `> 100` units.
- At least 2 valid monthly records are required for comparison.

---

## 4. Algorithm
1. **Start** and display the input mode menu (`1` for sample data, `2` for custom input).
2. Read the user's mode choice and populate `monthly_records` as a list of `(month_name, units, timely_paid)` tuples.
3. Validate that `monthly_records` contains at least 2 entries; otherwise display an error and stop.
4. For each tuple in `monthly_records`:
   1. Unpack `(month_name, units, timely_paid)`.
   2. If `units < 0`, display an invalid-record warning and continue to the next month.
   3. Calculate `energy_charge` progressively across slabs (`> 400`, `201–400`, `101–200`, `0–100`).
   4. Apply `surcharge` (10% if `units > 350`), `green_rebate` (5% if `units <= 100`), and `timely_rebate` (Rs. 50 if `timely_paid == "Y"`).
   5. Compute `total_bill = max(FIXED_CHARGE, FIXED_CHARGE + energy_charge + surcharge - green_rebate - timely_rebate)` and append to `valid_bills`.
5. If `len(valid_bills) >= 2`, iterate through `valid_bills` to compute total units, total amount, highest-bill month, and consecutive month-over-month differences.
6. Flag any month where percentage bill increase `> 25.0%` or unit jump `> 100` as `UNUSUAL INCREASE`.
7. Display the formatted billing summary report and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Select Input Mode (1: Sample, 2: Custom)"]
    B --> C{"Valid >= 2 Months?"}
    C -- "No" --> D["Print Input Error"] --> Z["Stop"]
    C -- "Yes" --> E["Loop Over Monthly Records"]
    E --> F{"Units >= 0?"}
    F -- "No" --> G["Log Invalid Record"] --> E
    F -- "Yes" --> H["Compute Progressive Slab Energy Charge"]
    H --> I["Apply Surcharge (>350) and Rebates (<=100 / Timely)"]
    I --> J["Store Valid Bill Tuple"]
    J --> K{"More Months?"}
    K -- "Yes" --> E
    K -- "No" --> L["Compare Consecutive Valid Months"]
    L --> M{"Bill Increase > 25% or Unit Jump > 100?"}
    M -- "Yes" --> N["Flag Unusual Increase"]
    M -- "No" --> O["Mark Normal"]
    N --> P["Print Final Summary Report"]
    O --> P
    P --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    DISPLAY "1. Sample Data  2. Custom Data"
    READ mode
    IF mode == "1" THEN
        SET monthly_records = preset list of (month, units, timely_flag) tuples
    ELSE IF mode == "2" THEN
        READ num_months
        IF num_months < 2 THEN PRINT error; EXIT ENDIF
        FOR i = 1 TO num_months DO
            READ m_name, units, paid_flag
            APPEND (m_name, units, paid_flag) TO monthly_records
        ENDFOR
    ENDIF

    SET FIXED_CHARGE = 100.0
    FOR each (month_name, units, timely_paid) IN monthly_records DO
        IF units < 0 THEN PRINT invalid record; CONTINUE ENDIF
        COMPUTE energy_charge using progressive slabs (8.0, 6.5, 4.5, 3.0)
        SET surcharge = 0.10 * energy_charge IF units > 350 ELSE 0
        SET green_rebate = 0.05 * energy_charge IF units <= 100 ELSE 0
        SET timely_rebate = 50.0 IF timely_paid == "Y" ELSE 0
        SET total_bill = MAX(FIXED_CHARGE, FIXED_CHARGE + energy_charge + surcharge - green_rebate - timely_rebate)
        APPEND (month_name, units, total_bill) TO valid_bills
    ENDFOR

    FOR i = 1 TO LEN(valid_bills) - 1 DO
        COMPUTE diff_bill, diff_units, pct_change FROM valid_bills[i-1] AND valid_bills[i]
        IF pct_change > 25.0 OR diff_units > 100 THEN
            FLAG unusual_months
        ENDIF
    ENDFOR
    PRINT billing summary report
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, primitive data types, arithmetic/relational/logical operators, `if/elif/else`, `for` loops, strings, lists, tuples, and tuple unpacking.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 6-month household dataset | Mode `1` | Bills computed for Jan–Jun (`Total: Rs.10228.25`, `Avg: Rs.1704.71`); 4 unusual increases flagged (Feb, Mar, Apr, Jun) | Matched expected breakdown; June highest at `Rs.3323.00`, 4 unusual increases flagged | Pass |
| **TC-02** | Custom 3-month dataset (July–Sept) | Mode `2`, `3` months: `July/100/Y`, `August/260/N`, `September/270/Y` | July `Rs.335.00`, Aug `Rs.1240.00`, Sept `Rs.1255.00`; Aug flagged as unusual spike (`+270.15%`), Sept normal (`+1.21%`) | Matched exactly (`Total: Rs.2830.00`, Aug flagged `+160 units`) | Pass |
| **TC-03** | Boundary validation for `< 2` months | Mode `2`, `1` month | Reject comparison and display clear error message | Printed `Error: Number of months must be an integer >= 2.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample Multi-Month Dataset
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom Multi-Month Comparison
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Invalid Month Count Validation
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
The Progressive Electricity Billing system accurately models multi-slab utility billing with surcharges, rebates, and fixed fees using strictly foundational Python constructs. Tuple unpacking and list iteration enable clean month-over-month comparison, reliably highlighting abnormal usage surges for household budget monitoring.
