# Case Study 42: Student Marks Matrix Analysis
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Lists, Nested Lists, Tuples, Unpacking

print("=" * 68)
print("          CASE STUDY 42: STUDENT MARKS MATRIX ANALYSIS")
print("=" * 68)

PASS_MARK = 40
LOW_AVG_THRESHOLD = 60.0

print("Select Input Mode:")
print("1. Load Sample Student Marks Matrix")
print("2. Enter Custom Student Marks Matrix")
mode = input("Enter choice (1 or 2): ").strip()

subjects = []
students = []
marks_matrix = []
valid_matrix = True

if mode == "1":
    subjects = ["Python", "Maths", "DBMS", "Physics", "English"]
    students = ["Aarav", "Bhavna", "Charan", "Diya", "Eshan"]
    marks_matrix = [
        [88, 92, 76, 54, 81],
        [95, 89, 91, 62, 85],
        [72, 65, 58, 41, 68],
        [95, 91, 88, 63, 85],
        [45, 52, 36, 38, 55]
    ]
elif mode == "2":
    s_cnt_str = input("Enter number of students: ").strip()
    sub_cnt_str = input("Enter number of subjects: ").strip()

    if not s_cnt_str.isdigit() or not sub_cnt_str.isdigit() or int(s_cnt_str) <= 0 or int(sub_cnt_str) <= 0:
        print("Error: Student and subject counts must be positive integers.")
        valid_matrix = False
    else:
        num_students = int(s_cnt_str)
        num_subjects = int(sub_cnt_str)
        for j in range(num_subjects):
            sub_name = input(f"Enter Subject {j + 1} name: ").strip()
            if sub_name == "":
                sub_name = "Sub" + str(j + 1)
            subjects.append(sub_name)

        for i in range(num_students):
            stu_name = input(f"\nEnter Student {i + 1} name: ").strip()
            if stu_name == "":
                stu_name = "Student" + str(i + 1)
            students.append(stu_name)
            row = []
            for j in range(num_subjects):
                m_str = input(f"  Mark in {subjects[j]} (0-100): ").strip()
                if m_str.isdigit() and 0 <= int(m_str) <= 100:
                    row.append(int(m_str))
                else:
                    print(f"  Error: Invalid mark '{m_str}'. Marks must be integers from 0 to 100.")
                    valid_matrix = False
                    break
            if not valid_matrix:
                break
            marks_matrix.append(row)
else:
    print("Invalid mode selected.")
    valid_matrix = False

if valid_matrix and len(marks_matrix) > 0:
    num_students = len(students)
    num_subjects = len(subjects)

    # Validate matrix dimensions and range
    for i in range(num_students):
        if len(marks_matrix[i]) != num_subjects:
            valid_matrix = False
            break
        for j in range(num_subjects):
            if marks_matrix[i][j] < 0 or marks_matrix[i][j] > 100:
                valid_matrix = False
                break

if valid_matrix and len(marks_matrix) > 0:
    print("\n" + "-" * 68)
    print("ROW-WISE (STUDENT) PERFORMANCE STATISTICS")
    print("-" * 68)

    student_totals = []
    top_total = -1
    top_performers = []

    for i in range(len(students)):
        row = marks_matrix[i]
        row_total = 0
        row_min = row[0]
        row_max = row[0]
        passed_all = True

        for j in range(len(row)):
            val = row[j]
            row_total = row_total + val
            if val < row_min:
                row_min = val
            if val > row_max:
                row_max = val
            if val < PASS_MARK:
                passed_all = False

        row_avg = round(row_total / len(row), 2)
        status = "PASS" if passed_all else "FAIL"
        student_totals.append((students[i], row_total, row_avg, status))

        if row_total > top_total:
            top_total = row_total
            top_performers = [(students[i], row_total, row_avg)]
        elif row_total == top_total:
            top_performers.append((students[i], row_total, row_avg))

        print(
            f"{students[i]:<10} | Marks: {str(row):<24} | Total: {row_total:>3} | "
            f"Avg: {row_avg:>6.2f} | Min: {row_min:>3} | Max: {row_max:>3} | {status}"
        )

    print("\n" + "-" * 68)
    print("COLUMN-WISE (SUBJECT) PERFORMANCE STATISTICS")
    print("-" * 68)

    low_avg_subjects = []

    for j in range(len(subjects)):
        col_total = 0
        col_min = marks_matrix[0][j]
        col_max = marks_matrix[0][j]
        pass_count = 0

        for i in range(len(students)):
            val = marks_matrix[i][j]
            col_total = col_total + val
            if val < col_min:
                col_min = val
            if val > col_max:
                col_max = val
            if val >= PASS_MARK:
                pass_count = pass_count + 1

        col_avg = round(col_total / len(students), 2)
        flag = "LOW AVERAGE" if col_avg < LOW_AVG_THRESHOLD else "Satisfactory"
        if col_avg < LOW_AVG_THRESHOLD:
            low_avg_subjects.append((subjects[j], col_avg))

        print(
            f"{subjects[j]:<10} | Avg: {col_avg:>6.2f} | Min: {col_min:>3} | "
            f"Max: {col_max:>3} | Passed: {pass_count}/{len(students)} | {flag}"
        )

    print("\n" + "=" * 68)
    print("MATRIX ANALYSIS HIGHLIGHTS")
    print("=" * 68)
    print("Top Performer(s):")
    for perf in top_performers:
        p_name, p_tot, p_avg = perf
        print(f"  - {p_name} (Total: {p_tot}, Average: {p_avg:.2f})")

    print(f"Subjects Below Threshold ({LOW_AVG_THRESHOLD:.1f} avg):")
    if len(low_avg_subjects) > 0:
        for item in low_avg_subjects:
            sub_n, sub_a = item
            print(f"  - {sub_n} (Average: {sub_a:.2f})")
    else:
        print("  - None (all subjects meet threshold)")
