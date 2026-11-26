# Case Study 58: Library Borrowing and Fine Reconciliation
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists, Tuples, Unpacking

print("=" * 68)
print("      CASE STUDY 58: LIBRARY BORROWING AND FINE RECONCILIATION")
print("=" * 68)

print("Select Input Mode:")
print("1. Run Sample Library Borrowing & Inventory Dataset")
print("2. Enter Custom Book Catalog & Borrowing Records")
mode = input("Enter choice (1 or 2): ").strip()

# Book tuple: (book_id, title, total_copies)
catalog = []
# Borrow tuple: (record_id, book_id, member_name, allowed_days, actual_days, returned_flag)
borrow_records = []
valid_input = True

if mode == "1":
    catalog = [
        ("BK101", "Python Foundations", 3),
        ("BK102", "Algorithms & Logic", 2),
        ("BK103", "Discrete Structures", 2),
        ("BK104", "Database Systems", 1)
    ]
    borrow_records = [
        ("REC01", "BK101", "Aarav", 14, 12, "Y"),
        ("REC02", "BK101", "Bhavna", 14, 19, "Y"),
        ("REC03", "BK101", "Charan", 14, 22, "N"),
        ("REC04", "BK102", "Diya", 14, 28, "N"),
        ("REC05", "BK102", "Eshan", 14, 14, "N"),
        ("REC06", "BK103", "Farah", 10, 17, "Y"),
        ("REC07", "BK104", "Gaurav", 7, 15, "N"),
        ("REC08", "BK104", "Harini", 7, 10, "N")
    ]
elif mode == "2":
    b_cnt_str = input("Enter number of books in catalog: ").strip()
    if not b_cnt_str.isdigit() or int(b_cnt_str) <= 0:
        print("Error: Book count must be a positive integer.")
        valid_input = False
    else:
        for i in range(int(b_cnt_str)):
            b_id = input(f"Book {i + 1} ID: ").strip().upper()
            b_title = input(f"Book {i + 1} Title: ").strip()
            c_str = input(f"Book {i + 1} Total Copies: ").strip()
            if c_str.isdigit():
                catalog.append((b_id, b_title, int(c_str)))
            else:
                print("Error: Copies must be a non-negative integer.")
                valid_input = False
                break

    if valid_input:
        r_cnt_str = input("\nEnter number of borrowing records: ").strip()
        if not r_cnt_str.isdigit() or int(r_cnt_str) <= 0:
            print("Error: Record count must be a positive integer.")
            valid_input = False
        else:
            for i in range(int(r_cnt_str)):
                print(f"\n--- Borrowing Record {i + 1} ---")
                r_id = input("Record ID: ").strip().upper()
                b_id = input("Book ID: ").strip().upper()
                m_name = input("Member Name: ").strip()
                allow_str = input("Allowed Days: ").strip()
                act_str = input("Actual Days Held: ").strip()
                ret_flag = input("Returned? (Y/N): ").strip().upper()
                if allow_str.isdigit() and act_str.isdigit() and (ret_flag == "Y" or ret_flag == "N"):
                    borrow_records.append((r_id, b_id, m_name, int(allow_str), int(act_str), ret_flag))
                else:
                    print("Error: Invalid days or return flag.")
                    valid_input = False
                    break
else:
    print("Invalid mode selected.")
    valid_input = False

if valid_input and len(catalog) > 0 and len(borrow_records) > 0:
    overdue_records = []
    unknown_book_records = []
    total_fines = 0

    print("\n" + "-" * 68)
    print("BORROWING & FINE EVALUATION")
    print("-" * 68)

    for rec in borrow_records:
        rec_id, b_id, member, allowed, actual, ret_flag = rec

        # Verify book exists in catalog
        book_exists = False
        for book in catalog:
            cat_id, cat_title, cat_copies = book
            if cat_id == b_id:
                book_exists = True
                break

        if not book_exists:
            unknown_book_records.append(rec)
            print(f"[{rec_id}] INVALID BOOK ID '{b_id}' for member {member}")
            continue

        delay = actual - allowed
        if delay < 0:
            delay = 0

        fine = 0
        rem_delay = delay
        if rem_delay > 10:
            fine = fine + (rem_delay - 10) * 20
            rem_delay = 10
        if rem_delay > 5:
            fine = fine + (rem_delay - 5) * 10
            rem_delay = 5
        if rem_delay > 0:
            fine = fine + rem_delay * 5

        total_fines = total_fines + fine
        status = "Returned" if ret_flag == "Y" else "Currently Issued"
        overdue_tag = "OVERDUE" if delay > 0 else "On-Time"

        if delay > 0:
            overdue_records.append((rec_id, b_id, member, delay, fine, status))

        print(
            f"[{rec_id}] {b_id} | {member:<8} | Allowed: {allowed:>2}d | Actual: {actual:>2}d | "
            f"Delay: {delay:>2}d | Fine: Rs.{fine:>3} | {overdue_tag:<7} | {status}"
        )

    print("\n" + "-" * 68)
    print("BOOK AVAILABILITY RECONCILIATION")
    print("-" * 68)

    anomalies = []
    for book in catalog:
        cat_id, cat_title, total_copies = book
        unreturned_count = 0

        for rec in borrow_records:
            rec_id, b_id, member, allowed, actual, ret_flag = rec
            if b_id == cat_id and ret_flag == "N":
                unreturned_count = unreturned_count + 1

        available = total_copies - unreturned_count
        recon_status = "OK"
        if available < 0:
            recon_status = "DISCREPANCY (Over-issued!)"
            anomalies.append((cat_id, cat_title, total_copies, unreturned_count))
        elif available == 0:
            recon_status = "Out of Stock"

        print(
            f"{cat_id} | {cat_title:<20} | Total: {total_copies} | "
            f"Issued: {unreturned_count} | Available: {available:>2} | {recon_status}"
        )

    print("\n" + "=" * 68)
    print("LIBRARY RECONCILIATION SUMMARY")
    print("=" * 68)
    print(f"Total Borrowing Records : {len(borrow_records)}")
    print(f"Overdue Records Found   : {len(overdue_records)}")
    print(f"Total Accrued Fines     : Rs.{total_fines}")
    print(f"Unknown Book Records    : {len(unknown_book_records)}")
    print(f"Inventory Discrepancies : {len(anomalies)}")
