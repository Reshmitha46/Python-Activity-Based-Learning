# Case Study 63: Multi-Product Price Fluctuation Analysis
# Syllabus Scope: Variables, Data Types, Operators, Conditionals, Loops, Strings, Lists, Nested Lists, Tuples, Unpacking

print("=" * 68)
print("    CASE STUDY 63: MULTI-PRODUCT PRICE FLUCTUATION ANALYSIS")
print("=" * 68)

print("Select Input Mode:")
print("1. Run Sample Multi-Product Price History")
print("2. Enter Custom Product Price Lists & Threshold")
mode = input("Enter choice (1 or 2): ").strip()

products = []
threshold_pct = 10.0
valid_input = True

if mode == "1":
    threshold_pct = 10.0
    products = [
        ("Laptop RAM 16GB", [3200.0, 3360.0, 3864.0, 3670.8, 3700.0]),
        ("SSD 1TB NVMe", [5500.0, 5400.0, 5350.0, 5300.0, 5250.0]),
        ("USB-C Hub", [1200.0, 1260.0, 1200.0, 1440.0, 1380.0]),
        ("Wireless Mouse", [800.0, 820.0, 810.0, 830.0, 825.0])
    ]
elif mode == "2":
    th_str = input("Enter volatility alert threshold % (e.g., 10.0): ").strip()
    if th_str.replace(".", "", 1).isdigit():
        threshold_pct = float(th_str)
    else:
        print("Error: Threshold must be a non-negative number.")
        valid_input = False

    if valid_input:
        p_cnt_str = input("Enter number of products: ").strip()
        if not p_cnt_str.isdigit() or int(p_cnt_str) <= 0:
            print("Error: Number of products must be a positive integer.")
            valid_input = False
        else:
            for i in range(int(p_cnt_str)):
                p_name = input(f"\nProduct {i + 1} name: ").strip()
                if p_name == "":
                    p_name = "Product-" + str(i + 1)
                prices_raw = input("Enter space-separated historical prices (min 2): ").strip().split()
                if len(prices_raw) < 2:
                    print("Error: At least 2 price points are required.")
                    valid_input = False
                    break
                p_list = []
                for token in prices_raw:
                    if token.replace(".", "", 1).isdigit() and float(token) > 0:
                        p_list.append(float(token))
                    else:
                        print(f"Error: Invalid price '{token}'. Prices must be > 0.")
                        valid_input = False
                        break
                if not valid_input:
                    break
                products.append((p_name, p_list))
else:
    print("Invalid mode selected.")
    valid_input = False

if valid_input and len(products) > 0:
    print("\n" + "-" * 68)
    print(f"PRICE FLUCTUATION ANALYSIS (Threshold: +/- {threshold_pct:.2f}%)")
    print("-" * 68)

    flagged_products = []
    most_volatile_name = ""
    most_volatile_fluct = -1.0

    for item in products:
        p_name, price_list = item
        pct_changes = []
        max_abs_fluct = 0.0
        max_signed_fluct = 0.0

        for i in range(1, len(price_list)):
            prev_p = price_list[i - 1]
            curr_p = price_list[i]
            pct = round(((curr_p - prev_p) / prev_p) * 100, 2)
            pct_changes.append(pct)

            abs_pct = abs(pct)
            if abs_pct > max_abs_fluct:
                max_abs_fluct = abs_pct
                max_signed_fluct = pct

        net_pct = round(((price_list[-1] - price_list[0]) / price_list[0]) * 100, 2)
        exceeds = max_abs_fluct > threshold_pct

        if exceeds:
            flagged_products.append((p_name, max_signed_fluct, net_pct))

        if max_abs_fluct > most_volatile_fluct:
            most_volatile_fluct = max_abs_fluct
            most_volatile_name = p_name

        status = "FLAGGED (Exceeds Threshold)" if exceeds else "Within Threshold"
        print(f"\nProduct          : {p_name}")
        print(f"  Price History  : {price_list}")
        print(f"  Period % Changes: {pct_changes}")
        print(f"  Max Fluctuation: {max_signed_fluct:+.2f}% | Net Change: {net_pct:+.2f}%")
        print(f"  Status         : {status}")

    print("\n" + "=" * 68)
    print("VOLATILITY SUMMARY")
    print("=" * 68)
    print(f"Products Analysed          : {len(products)}")
    print(f"Threshold Limit            : {threshold_pct:.2f}%")
    print(f"Most Volatile Product      : {most_volatile_name} ({most_volatile_fluct:.2f}% max swing)")
    if len(flagged_products) > 0:
        print("Flagged Volatile Products  :")
        for fp in flagged_products:
            fn, fm, fnet = fp
            print(f"  - {fn}: max swing {fm:+.2f}%, net change {fnet:+.2f}%")
    else:
        print("Flagged Volatile Products  : None")
