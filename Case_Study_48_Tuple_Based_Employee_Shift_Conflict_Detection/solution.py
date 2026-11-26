# Case Study 48: Tuple-Based Employee Shift Conflict Detection
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists, Tuples, Unpacking

print("=" * 68)
print("    CASE STUDY 48: TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 68)

print("Select Input Mode:")
print("1. Run Sample Employee Shift Schedule")
print("2. Enter Custom Shift Tuples")
mode = input("Enter choice (1 or 2): ").strip()

shifts = []
valid_input = True

if mode == "1":
    # Tuple format: (emp_id, emp_name, day, start_hhmm, end_hhmm)
    shifts = [
        ("E101", "Aarav", "Mon", 900, 1300),
        ("E101", "Aarav", "Mon", 1230, 1630),
        ("E101", "Aarav", "Tue", 900, 1300),
        ("E102", "Bhavna", "Mon", 800, 1200),
        ("E102", "Bhavna", "Mon", 1200, 1600),
        ("E103", "Charan", "Wed", 1400, 1800),
        ("E103", "Charan", "Wed", 1500, 1900),
        ("E103", "Charan", "Wed", 1830, 2100),
        ("E104", "Diya", "Thu", 1000, 1400)
    ]
elif mode == "2":
    cnt_str = input("Enter number of shift records: ").strip()
    if not cnt_str.isdigit() or int(cnt_str) <= 0:
        print("Error: Number of shifts must be a positive integer.")
        valid_input = False
    else:
        cnt = int(cnt_str)
        for i in range(cnt):
            print(f"\n--- Shift {i + 1} ---")
            emp_id = input("Employee ID (e.g., E101): ").strip().upper()
            emp_name = input("Employee Name: ").strip()
            day = input("Day (e.g., Mon, Tue): ").strip().title()
            st_str = input("Start time in HHMM (e.g., 900 or 1430): ").strip()
            en_str = input("End time in HHMM (e.g., 1300 or 1800): ").strip()
            if st_str.isdigit() and en_str.isdigit():
                shifts.append((emp_id, emp_name, day, int(st_str), int(en_str)))
            else:
                print("Error: Times must be numeric HHMM values.")
                valid_input = False
                break
else:
    print("Invalid mode selected.")
    valid_input = False

if valid_input and len(shifts) > 0:
    valid_shifts = []
    invalid_shifts = []

    print("\n" + "-" * 68)
    print("SHIFT VALIDATION & SCHEDULE LIST")
    print("-" * 68)

    for s in shifts:
        e_id, e_name, day, st, en = s
        st_hr = st // 100
        st_min = st % 100
        en_hr = en // 100
        en_min = en % 100

        is_valid_time = (
            0 <= st <= 2359 and 0 <= en <= 2359
            and st_min < 60 and en_min < 60
            and st < en
        )
        if e_id == "" or e_name == "" or day == "" or not is_valid_time:
            invalid_shifts.append(s)
            print(f"INVALID SHIFT : {s}")
        else:
            st_total_min = st_hr * 60 + st_min
            en_total_min = en_hr * 60 + en_min
            valid_shifts.append((e_id, e_name, day, st, en, st_total_min, en_total_min))
            print(f"VALID   SHIFT : {e_id} ({e_name:<7}) | {day:<3} | {st:04d} - {en:04d}")

    conflicts = []
    conflicted_employees = []
    all_employees = []

    for vs in valid_shifts:
        e_id, e_name, day, st, en, st_m, en_m = vs
        emp_pair = (e_id, e_name)
        if emp_pair not in all_employees:
            all_employees.append(emp_pair)

    for i in range(len(valid_shifts)):
        id1, name1, day1, st1, en1, st1_m, en1_m = valid_shifts[i]
        for j in range(i + 1, len(valid_shifts)):
            id2, name2, day2, st2, en2, st2_m, en2_m = valid_shifts[j]

            if id1 == id2 and day1 == day2:
                # Strict overlap check (touching endpoints e.g. 1200 and 1200 do NOT conflict)
                if st1_m < en2_m and st2_m < en1_m:
                    overlap_start = st1_m if st1_m > st2_m else st2_m
                    overlap_end = en1_m if en1_m < en2_m else en2_m
                    overlap_mins = overlap_end - overlap_start
                    conflicts.append((id1, name1, day1, (st1, en1), (st2, en2), overlap_mins))
                    if (id1, name1) not in conflicted_employees:
                        conflicted_employees.append((id1, name1))

    conflict_free = []
    for emp in all_employees:
        if emp not in conflicted_employees:
            conflict_free.append(emp)

    print("\n" + "-" * 68)
    print("DETECTED OVERLAPPING ASSIGNMENTS")
    print("-" * 68)
    if len(conflicts) > 0:
        for c in conflicts:
            cid, cname, cday, s_pair1, s_pair2, o_mins = c
            s1_a, s1_b = s_pair1
            s2_a, s2_b = s_pair2
            print(
                f"CONFLICT | {cid} ({cname}) on {cday}: "
                f"{s1_a:04d}-{s1_b:04d} overlaps {s2_a:04d}-{s2_b:04d} ({o_mins} mins overlap)"
            )
    else:
        print("No overlapping shift assignments detected.")

    print("\n" + "=" * 68)
    print("SHIFT AUDIT SUMMARY")
    print("=" * 68)
    print(f"Total Valid Shifts      : {len(valid_shifts)}")
    print(f"Invalid Shift Records   : {len(invalid_shifts)}")
    print(f"Total Conflicts Found   : {len(conflicts)}")
    print("Conflicted Employees    :", conflicted_employees if len(conflicted_employees) > 0 else "None")
    print("Conflict-Free Employees :", conflict_free if len(conflict_free) > 0 else "None")
