# Case Study 70: Multi-Stage Scholarship Shortlisting
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Lists, Tuples, Unpacking

print("=" * 68)
print("      CASE STUDY 70: MULTI-STAGE SCHOLARSHIP SHORTLISTING")
print("=" * 68)

MIN_MARKS_PCT = 75.0
MIN_ATTENDANCE_PCT = 80.0
MAX_FAMILY_INCOME = 500000.0

print("Select Input Mode:")
print("1. Run Sample Scholarship Applicants (Quota = 3)")
print("2. Enter Custom Applicants & Scholarship Quota")
mode = input("Enter choice (1 or 2): ").strip()

# Applicant tuple: (app_id, name, marks_pct, attendance_pct, family_income)
applicants = []
quota = 3
valid_input = True

if mode == "1":
    quota = 3
    applicants = [
        ("APP101", "Aarav", 91.5, 92.0, 320000.0),
        ("APP102", "Bhavna", 91.5, 88.0, 250000.0),
        ("APP103", "Charan", 72.0, 95.0, 200000.0),
        ("APP104", "Diya", 86.0, 78.0, 300000.0),
        ("APP105", "Eshan", 88.0, 85.0, 620000.0),
        ("APP106", "Farah", 84.5, 90.0, 410000.0),
        ("APP107", "Gaurav", 91.5, 94.0, 250000.0),
        ("APP108", "Harini", 79.0, 83.0, 180000.0)
    ]
elif mode == "2":
    q_str = input("Enter scholarship quota (positive integer): ").strip()
    c_str = input("Enter number of applicants: ").strip()
    if not q_str.isdigit() or int(q_str) <= 0 or not c_str.isdigit() or int(c_str) <= 0:
        print("Error: Quota and applicant count must be positive integers.")
        valid_input = False
    else:
        quota = int(q_str)
        for i in range(int(c_str)):
            print(f"\n--- Applicant {i + 1} ---")
            a_id = input("Applicant ID: ").strip().upper()
            a_name = input("Name: ").strip()
            mk_str = input("Academic Marks % (0-100): ").strip()
            at_str = input("Attendance % (0-100): ").strip()
            inc_str = input("Annual Family Income (Rs.): ").strip()
            if (
                mk_str.replace(".", "", 1).isdigit()
                and at_str.replace(".", "", 1).isdigit()
                and inc_str.replace(".", "", 1).isdigit()
            ):
                mk = float(mk_str)
                at = float(at_str)
                inc = float(inc_str)
                if 0 <= mk <= 100 and 0 <= at <= 100 and inc >= 0:
                    applicants.append((a_id, a_name, mk, at, inc))
                else:
                    print("Error: Marks/Attendance must be 0-100 and income >= 0.")
                    valid_input = False
                    break
            else:
                print("Error: Numeric values required for marks, attendance, and income.")
                valid_input = False
                break
else:
    print("Invalid mode selected.")
    valid_input = False

if valid_input and len(applicants) > 0:
    eligible = []
    rejected = []

    print("\n" + "-" * 68)
    print("STAGE 1-3: ELIGIBILITY SCREENING")
    print(f"(Marks >= {MIN_MARKS_PCT}%, Attendance >= {MIN_ATTENDANCE_PCT}%, Income <= Rs.{MAX_FAMILY_INCOME:.0f})")
    print("-" * 68)

    for app in applicants:
        app_id, name, marks, attendance, income = app
        reasons = []

        if marks < MIN_MARKS_PCT:
            reasons.append(f"Stage 1 (Academic): {marks:.1f}% < {MIN_MARKS_PCT}%")
        if attendance < MIN_ATTENDANCE_PCT:
            reasons.append(f"Stage 2 (Attendance): {attendance:.1f}% < {MIN_ATTENDANCE_PCT}%")
        if income > MAX_FAMILY_INCOME:
            reasons.append(f"Stage 3 (Income): Rs.{income:.0f} > Rs.{MAX_FAMILY_INCOME:.0f}")

        if len(reasons) == 0:
            eligible.append(app)
            print(f"[{app_id}] {name:<8} | ELIGIBLE | Marks: {marks:>5.1f}% | Att: {attendance:>5.1f}% | Inc: Rs.{income:>8.0f}")
        else:
            rejected.append((app_id, name, reasons))
            print(f"[{app_id}] {name:<8} | REJECTED | {'; '.join(reasons)}")

    # Stage 4: Manual deterministic ranking (Bubble sort without lambda)
    # Priority: Higher marks -> Lower income -> Higher attendance -> Alphabetical app_id
    n_elig = len(eligible)
    for i in range(n_elig):
        for j in range(0, n_elig - i - 1):
            id1, n1, m1, a1, inc1 = eligible[j]
            id2, n2, m2, a2, inc2 = eligible[j + 1]

            swap = False
            if m1 < m2:
                swap = True
            elif m1 == m2:
                if inc1 > inc2:
                    swap = True
                elif inc1 == inc2:
                    if a1 < a2:
                        swap = True
                    elif a1 == a2 and id1 > id2:
                        swap = True

            if swap:
                temp = eligible[j]
                eligible[j] = eligible[j + 1]
                eligible[j + 1] = temp

    awarded = eligible[:quota]
    waitlisted = eligible[quota:]

    print("\n" + "-" * 68)
    print(f"STAGE 4: RANKED SHORTLIST (QUOTA = {quota})")
    print("-" * 68)

    if len(awarded) > 0:
        print("AWARDED CANDIDATES:")
        for rank in range(len(awarded)):
            aid, aname, amk, aat, ainc = awarded[rank]
            print(
                f"  Rank {rank + 1}: [{aid}] {aname:<8} | Marks: {amk:>5.1f}% | "
                f"Income: Rs.{ainc:>8.0f} | Attendance: {aat:>5.1f}%"
            )
    else:
        print("AWARDED CANDIDATES: None (no eligible applicants)")

    if len(waitlisted) > 0:
        print("\nWAITLISTED CANDIDATES:")
        for idx in range(len(waitlisted)):
            aid, aname, amk, aat, ainc = waitlisted[idx]
            print(
                f"  Rank {len(awarded) + idx + 1}: [{aid}] {aname:<8} | Marks: {amk:>5.1f}% | "
                f"Income: Rs.{ainc:>8.0f} | Attendance: {aat:>5.1f}%"
            )

    print("\n" + "=" * 68)
    print("SHORTLISTING SUMMARY")
    print("=" * 68)
    print(f"Total Applicants : {len(applicants)}")
    print(f"Eligible Pool    : {len(eligible)}")
    print(f"Rejected         : {len(rejected)}")
    print(f"Awarded (Quota)  : {len(awarded)}")
    print(f"Waitlisted       : {len(waitlisted)}")
