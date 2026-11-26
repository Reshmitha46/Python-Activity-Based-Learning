# Case Study 63: Multi-Product Price Fluctuation Analysis

## 1. Problem Statement
Implement a Python analytics tool that processes historical price lists across multiple products, computes period-over-period percentage changes and net price change, identifies each product's maximum fluctuation, and flags products exceeding a user-supplied volatility threshold.

---

## 2. Objectives
- Store multi-period price histories per product using tuples containing a name and a price list.
- Compute consecutive period-over-period percentage changes and net start-to-end change.
- Track maximum absolute price swing (preserving sign) for every product.
- Flag all products breaching the volatility threshold and identify the single most volatile product.

---

## 3. Assumptions
- Every product requires at least **2** positive historical price points (`price > 0`) to prevent division-by-zero errors.
- Period percentage change is calculated as `((curr_price - prev_price) / prev_price) * 100`.
- A product is flagged if `abs(max_fluctuation) > threshold_pct`.
- Threshold percentage must be a non-negative number (`>= 0`).

---

## 4. Algorithm
1. **Start** and select mode (`1` for sample 4-product dataset with 10% threshold, `2` for custom threshold and price lists).
2. Validate threshold (`>= 0`), product count (`>= 1`), and at least 2 positive prices per product.
3. For each `(p_name, price_list)` tuple:
   1. Initialize `pct_changes = []`, `max_abs_fluct = 0.0`, `max_signed_fluct = 0.0`.
   2. Loop `i` from `1` to `len(price_list) - 1`:
      - Compute `pct = round(((price_list[i] - price_list[i-1]) / price_list[i-1]) * 100, 2)` and append to `pct_changes`.
      - If `abs(pct) > max_abs_fluct`, update `max_abs_fluct` and `max_signed_fluct`.
   3. Compute `net_pct = round(((price_list[-1] - price_list[0]) / price_list[0]) * 100, 2)`.
   4. If `max_abs_fluct > threshold_pct`, append `(p_name, max_signed_fluct, net_pct)` to `flagged_products`.
   5. Update `most_volatile_name` and `most_volatile_fluct` if `max_abs_fluct` is the highest seen.
4. Print the volatility summary report and **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Read Mode, Threshold % & Product Price Lists"]
    B --> C{"Valid Threshold & >= 2 Positive Prices?"}
    C -- "No" --> D["Print Validation Error"] --> Z["Stop"]
    C -- "Yes" --> E["Select Next Product Tuple"]
    E --> F["Loop Periods i = 1..len-1: Compute % Change"]
    F --> G["Update Max Absolute & Signed Fluctuation"]
    G --> H["Compute Net Start-to-End % Change"]
    H --> I{"Max Abs Fluctuation > Threshold?"}
    I -- "Yes" --> J["Flag Product & Update Most Volatile"]
    I -- "No" --> K["Mark Within Threshold"]
    J --> L{"More Products?"}
    K --> L
    L -- "Yes" --> E
    L -- "No" --> M["Print Volatility Summary"] --> Z
```

---

## 6. Pseudocode

```text
BEGIN
    LOAD threshold_pct, products list of (p_name, price_list)
    VALIDATE threshold_pct >= 0 and LEN(price_list) >= 2 with prices > 0

    SET flagged_products = [], most_volatile_fluct = -1.0
    FOR each (p_name, price_list) IN products DO
        SET pct_changes = [], max_abs_fluct = 0.0, max_signed_fluct = 0.0
        FOR i = 1 TO LEN(price_list) - 1 DO
            pct = ROUND(((price_list[i] - price_list[i-1]) / price_list[i-1]) * 100, 2)
            APPEND pct TO pct_changes
            IF ABS(pct) > max_abs_fluct THEN
                max_abs_fluct = ABS(pct); max_signed_fluct = pct
            ENDIF
        ENDFOR
        net_pct = ROUND(((price_list[-1] - price_list[0]) / price_list[0]) * 100, 2)
        IF max_abs_fluct > threshold_pct THEN APPEND (p_name, max_signed_fluct, net_pct) TO flagged_products ENDIF
        IF max_abs_fluct > most_volatile_fluct THEN UPDATE most_volatile_name, most_volatile_fluct ENDIF
    ENDFOR
    PRINT volatility summary
END
```

---

## 7. Python Source Code
- **Source File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Uses only variables, floats, lists, nested structures, tuples, tuple unpacking, `for` loops, and conditionals.

---

## 8. Test Cases

| Test Case ID | Description | Input Provided | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Sample 4-product history (`Threshold = 10%`) | Mode `1` | `Laptop RAM 16GB` (`+15.00%`) and `USB-C Hub` (`+20.00%`) flagged; `USB-C Hub` most volatile | Matched exactly (`2` flagged, `USB-C Hub 20.00%` most volatile) | Pass |
| **TC-02** | Custom 2 products (`Threshold = 8%`) | Mode `2`, `8.0`, `Keyboard (1000 1120 1080)`, `Cable (200 205 210)` | `Keyboard` flagged (`+12.00%` max swing); `Cable` within threshold (`+2.50%`) | Matched exactly (`Keyboard` flagged, `Most Volatile: Keyboard 12.00%`) | Pass |
| **TC-03** | Insufficient price history validation (1 price) | Mode `2`, `10`, `1`, `Monitor`, `12000` | Reject single-price input | Printed `Error: At least 2 price points are required.` | Pass |

---

## 9. Output Screenshots

### Test Case 1 — Sample 4-Product Price History
![Test Case 1 Output](./screenshots/test_case_1.png)

### Test Case 2 — Custom 8% Threshold Analysis
![Test Case 2 Output](./screenshots/test_case_2.png)

### Test Case 3 — Insufficient Price Points Validation
![Test Case 3 Output](./screenshots/test_case_3.png)

---

## 10. Conclusion
Iterating through sequential price pairs cleanly surfaces both sudden period spikes and cumulative price trends, giving procurement and pricing teams immediate alerts when volatility crosses policy limits.
