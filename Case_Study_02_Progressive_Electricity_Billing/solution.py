# Case Study 02: Progressive Electricity Billing
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Lists, Tuples, Unpacking

print("=" * 68)
print("        CASE STUDY 02: PROGRESSIVE ELECTRICITY BILLING SYSTEM")
print("=" * 68)

print("Select Input Mode:")
print("1. Load Sample Household Multi-Month Data")
print("2. Enter Custom Monthly Consumption Data")
mode = input("Enter choice (1 or 2): ").strip()

monthly_records = []

if mode == "1":
    monthly_records = [
        ("January", 95, "Y"),
        ("February", 180, "Y"),
        ("March", 240, "N"),
        ("April", 420, "N"),
        ("May", 390, "Y"),
        ("June", 510, "N")
    ]
elif mode == "2":
    count_str = input("Enter number of months to compare (minimum 2): ").strip()
    if not count_str.isdigit() or int(count_str) < 2:
        print("Error: Number of months must be an integer >= 2.")
        monthly_records = []
    else:
        num_months = int(count_str)
        for i in range(num_months):
            print("\n--- Month", i + 1, "---")
            m_name = input("Month name: ").strip()
            if m_name == "":
                m_name = "Month-" + str(i + 1)
            units_str = input("Units consumed (kWh): ").strip()
            if not units_str.isdigit():
                print("Invalid units entered. Treating as -1 (invalid record).")
                units_val = -1
            else:
                units_val = int(units_str)
            paid_flag = input("Timely payment? (Y/N): ").strip().upper()
            if paid_flag != "Y":
                paid_flag = "N"
            monthly_records.append((m_name, units_val, paid_flag))
else:
    print("Invalid mode selected. Exiting.")

if len(monthly_records) >= 2:
    FIXED_CHARGE = 100.00
    TIMELY_REBATE = 50.00
    UNUSUAL_PCT_THRESHOLD = 25.0
    UNUSUAL_UNIT_JUMP = 100

    bill_summary = []
    valid_bills = []
    unusual_months = []

    print("\n" + "-" * 68)
    print("MONTHLY BILL BREAKDOWN")
    print("-" * 68)

    for idx in range(len(monthly_records)):
        month_name, units, timely_paid = monthly_records[idx]

        if units < 0:
            print(f"[{month_name}] INVALID RECORD: Negative units ({units}) cannot be billed.")
            continue

        # Progressive slab calculation
        energy_charge = 0.0
        remaining = units

        if remaining > 400:
            slab4_units = remaining - 400
            energy_charge = energy_charge + (slab4_units * 8.00)
            remaining = 400
        if remaining > 200:
            slab3_units = remaining - 200
            energy_charge = energy_charge + (slab3_units * 6.50)
            remaining = 200
        if remaining > 100:
            slab2_units = remaining - 100
            energy_charge = energy_charge + (slab2_units * 4.50)
            remaining = 100
        if remaining > 0:
            energy_charge = energy_charge + (remaining * 3.00)

        # Surcharge and Rebates
        surcharge = 0.0
        if units > 350:
            surcharge = round(energy_charge * 0.10, 2)

        green_rebate = 0.0
        if units <= 100:
            green_rebate = round(energy_charge * 0.05, 2)

        timely_rebate = 0.0
        if timely_paid == "Y":
            timely_rebate = TIMELY_REBATE

        total_bill = round(FIXED_CHARGE + energy_charge + surcharge - green_rebate - timely_rebate, 2)
        if total_bill < FIXED_CHARGE:
            total_bill = FIXED_CHARGE

        record_tuple = (month_name, units, energy_charge, surcharge, green_rebate + timely_rebate, total_bill)
        bill_summary.append(record_tuple)
        valid_bills.append((month_name, units, total_bill))

        print(
            f"{month_name:<10} | Units: {units:>4} | Energy: Rs.{energy_charge:>8.2f} | "
            f"Surcharge: Rs.{surcharge:>6.2f} | Rebate: Rs.{(green_rebate + timely_rebate):>6.2f} | "
            f"Net Bill: Rs.{total_bill:>8.2f}"
        )

    if len(valid_bills) >= 2:
        print("\n" + "-" * 68)
        print("MONTH-OVER-MONTH COMPARISON & UNUSUAL INCREASE DETECTION")
        print("-" * 68)

        total_amount = 0.0
        total_units = 0
        highest_month = valid_bills[0][0]
        highest_bill = valid_bills[0][2]

        for i in range(len(valid_bills)):
            m_curr, u_curr, b_curr = valid_bills[i]
            total_amount = total_amount + b_curr
            total_units = total_units + u_curr

            if b_curr > highest_bill:
                highest_bill = b_curr
                highest_month = m_curr

            if i > 0:
                m_prev, u_prev, b_prev = valid_bills[i - 1]
                diff_bill = round(b_curr - b_prev, 2)
                diff_units = u_curr - u_prev
                pct_change = round((diff_bill / b_prev) * 100, 2)

                status = "Normal"
                if pct_change > UNUSUAL_PCT_THRESHOLD or diff_units > UNUSUAL_UNIT_JUMP:
                    status = "UNUSUAL INCREASE"
                    unusual_months.append((m_curr, m_prev, diff_units, diff_bill, pct_change))

                print(
                    f"{m_prev} -> {m_curr:<10} | Unit Diff: {diff_units:>+5} | "
                    f"Bill Diff: Rs.{diff_bill:>+8.2f} ({pct_change:>+6.2f}%) | Status: {status}"
                )

        avg_bill = round(total_amount / len(valid_bills), 2)
        avg_units = round(total_units / len(valid_bills), 2)

        print("\n" + "=" * 68)
        print("BILLING SUMMARY REPORT")
        print("=" * 68)
        print(f"Total Valid Months Analysed : {len(valid_bills)}")
        print(f"Total Units Consumed        : {total_units} kWh (Avg: {avg_units} kWh/month)")
        print(f"Total Billed Amount         : Rs.{total_amount:.2f} (Avg: Rs.{avg_bill:.2f}/month)")
        print(f"Highest Bill Month          : {highest_month} (Rs.{highest_bill:.2f})")

        if len(unusual_months) > 0:
            print("Unusual Increases Flagged   :")
            for item in unusual_months:
                m_c, m_p, du, db, pc = item
                print(f"  - {m_c} (vs {m_p}): +{du} units, +Rs.{db:.2f} ({pc:.2f}% increase)")
        else:
            print("Unusual Increases Flagged   : None")
    else:
        print("\nNot enough valid monthly records to perform comparison.")
