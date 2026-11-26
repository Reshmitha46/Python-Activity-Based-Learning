# Case Study 13: ATM Transaction Sequence Simulation
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists, Tuples, Unpacking

print("=" * 68)
print("        CASE STUDY 13: ATM TRANSACTION SEQUENCE SIMULATION")
print("=" * 68)

PER_TXN_WITHDRAWAL_LIMIT = 10000.00
DAILY_WITHDRAWAL_LIMIT = 25000.00
MIN_BALANCE_REQUIRED = 500.00

print("Select Input Mode:")
print("1. Run Preset ATM Transaction Sequence")
print("2. Enter Custom Initial Balance & Transactions")
mode = input("Enter choice (1 or 2): ").strip()

balance = 0.0
transactions = []
valid_setup = True

if mode == "1":
    balance = 15000.00
    transactions = [
        ("TXN101", "D", 5000.00),
        ("TXN102", "W", 8000.00),
        ("TXN103", "W", 12000.00),
        ("TXN104", "W", 9500.00),
        ("TXN105", "D", -500.00),
        ("TXN106", "X", 1000.00),
        ("TXN107", "W", 7500.00),
        ("TXN108", "W", 4800.00),
        ("TXN109", "D", 2000.00)
    ]
elif mode == "2":
    bal_str = input("Enter opening balance (Rs.): ").strip()
    if bal_str.replace(".", "", 1).isdigit():
        balance = float(bal_str)
    else:
        print("Error: Opening balance must be a non-negative number.")
        valid_setup = False

    if valid_setup:
        n_str = input("Enter number of transactions: ").strip()
        if not n_str.isdigit() or int(n_str) <= 0:
            print("Error: Number of transactions must be a positive integer.")
            valid_setup = False
        else:
            n_txns = int(n_str)
            for i in range(n_txns):
                print(f"\n--- Transaction {i + 1} ---")
                t_id = input("Transaction ID (e.g., TXN01): ").strip().upper()
                if t_id == "":
                    t_id = "TXN" + str(i + 1)
                t_type = input("Type (D for Deposit / W for Withdrawal): ").strip().upper()
                amt_str = input("Amount (Rs.): ").strip()
                if amt_str.lstrip("-").replace(".", "", 1).isdigit():
                    amt = float(amt_str)
                else:
                    amt = -1.0
                transactions.append((t_id, t_type, amt))
else:
    print("Invalid mode selected. Exiting.")
    valid_setup = False

if valid_setup and len(transactions) > 0:
    opening_balance = balance
    daily_withdrawn = 0.0
    total_deposited = 0.0
    accepted_records = []
    rejected_records = []

    print("\n" + "-" * 68)
    print(f"Opening Balance       : Rs.{opening_balance:.2f}")
    print(f"Per-Txn Withdraw Limit: Rs.{PER_TXN_WITHDRAWAL_LIMIT:.2f}")
    print(f"Daily Withdraw Limit  : Rs.{DAILY_WITHDRAWAL_LIMIT:.2f}")
    print(f"Minimum Balance Rule  : Rs.{MIN_BALANCE_REQUIRED:.2f}")
    print("-" * 68)
    print("PROCESSING TRANSACTIONS...")
    print("-" * 68)

    for txn in transactions:
        txn_id, txn_type, amount = txn

        if txn_type != "D" and txn_type != "W":
            reason = f"Invalid transaction type '{txn_type}'"
            rejected_records.append((txn_id, txn_type, amount, reason))
            print(f"[{txn_id}] REJECTED | Type: {txn_type} | Amt: Rs.{amount:>9.2f} | Reason: {reason}")
            continue

        if amount <= 0:
            reason = "Amount must be greater than zero"
            rejected_records.append((txn_id, txn_type, amount, reason))
            print(f"[{txn_id}] REJECTED | Type: {txn_type} | Amt: Rs.{amount:>9.2f} | Reason: {reason}")
            continue

        if txn_type == "D":
            balance = round(balance + amount, 2)
            total_deposited = round(total_deposited + amount, 2)
            accepted_records.append((txn_id, "Deposit", amount, balance))
            print(f"[{txn_id}] ACCEPTED | Deposit    | Amt: Rs.{amount:>9.2f} | Balance: Rs.{balance:>9.2f}")

        elif txn_type == "W":
            if amount > PER_TXN_WITHDRAWAL_LIMIT:
                reason = f"Exceeds per-txn limit (Rs.{PER_TXN_WITHDRAWAL_LIMIT:.2f})"
                rejected_records.append((txn_id, txn_type, amount, reason))
                print(f"[{txn_id}] REJECTED | Withdrawal | Amt: Rs.{amount:>9.2f} | Reason: {reason}")
            elif daily_withdrawn + amount > DAILY_WITHDRAWAL_LIMIT:
                reason = f"Exceeds daily limit (Rs.{DAILY_WITHDRAWAL_LIMIT:.2f})"
                rejected_records.append((txn_id, txn_type, amount, reason))
                print(f"[{txn_id}] REJECTED | Withdrawal | Amt: Rs.{amount:>9.2f} | Reason: {reason}")
            elif balance - amount < MIN_BALANCE_REQUIRED:
                reason = f"Violates min balance (Rs.{MIN_BALANCE_REQUIRED:.2f})"
                rejected_records.append((txn_id, txn_type, amount, reason))
                print(f"[{txn_id}] REJECTED | Withdrawal | Amt: Rs.{amount:>9.2f} | Reason: {reason}")
            else:
                balance = round(balance - amount, 2)
                daily_withdrawn = round(daily_withdrawn + amount, 2)
                accepted_records.append((txn_id, "Withdrawal", amount, balance))
                print(f"[{txn_id}] ACCEPTED | Withdrawal | Amt: Rs.{amount:>9.2f} | Balance: Rs.{balance:>9.2f}")

    print("\n" + "=" * 68)
    print("ATM TRANSACTION SUMMARY REPORT")
    print("=" * 68)
    print(f"Opening Balance        : Rs.{opening_balance:.2f}")
    print(f"Total Deposited        : Rs.{total_deposited:.2f}")
    print(f"Total Withdrawn        : Rs.{daily_withdrawn:.2f}")
    print(f"Closing Balance        : Rs.{balance:.2f}")
    print(f"Total Transactions     : {len(transactions)}")
    print(f"Accepted Transactions  : {len(accepted_records)}")
    print(f"Rejected Transactions  : {len(rejected_records)}")
    print(f"Remaining Daily Limit  : Rs.{(DAILY_WITHDRAWAL_LIMIT - daily_withdrawn):.2f}")
