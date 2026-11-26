# Python-Activity-Based-Learning

Complete Python Activity-Based Learning (ABL) submission containing **10 selected case studies** implemented strictly within the assigned foundational Python syllabus.

---

## Syllabus Compliance

All Python solutions (`solution.py`) are implemented using **only** the assigned syllabus topics:
- Computational Thinking, Algorithms, Flowcharts, and Pseudocode
- Variables, Primitive Data Types (`int`, `float`, `str`, `bool`), and Operators
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`for`, `while`, nested loops, `break`, `continue`)
- Strings & String Manipulation, Pattern Generation
- Lists, Nested Lists, Tuples, Tuple Operations, and Tuple Unpacking

> **Strict Constraint Verified:** None of the solutions use user-defined functions (`def`), classes, external `import`s, dictionaries (`dict`), sets (`set`), comprehensions, `lambda`, or exception-handling blocks (`try`/`except`). Every script was verified via Python AST inspection and executed across 3 test cases (30 passing runs total).

---

## Mandatory Deliverables Checklist (Included Per Case Study)

Every case study directory contains a complete `README.md`, runnable `solution.py`, and `screenshots/` folder covering all 10 required deliverables:
1. Problem Statement
2. Objectives
3. Assumptions
4. Algorithm
5. Flowchart (Mermaid diagram)
6. Pseudocode
7. Python Source Code (`solution.py`)
8. Test Cases (Normal, Edge/Boundary, and Validation Cases)
9. Output Screenshots (Captured from real `Python 3.13.14` runs)
10. Conclusion

---

## Selected 10 Case Studies Index

| # | Case Study | Core Syllabus Focus | Folder & Report | Source |
| :-: | :--- | :--- | :--- | :--- |
| **02** | Progressive Electricity Billing | Conditionals, operators, slabs, lists, tuple unpacking | [Case Study 02](./Case_Study_02_Progressive_Electricity_Billing/README.md) | [solution.py](./Case_Study_02_Progressive_Electricity_Billing/solution.py) |
| **13** | ATM Transaction Sequence Simulation | Loops, validation rules, running state, tuples, lists | [Case Study 13](./Case_Study_13_ATM_Transaction_Simulation/README.md) | [solution.py](./Case_Study_13_ATM_Transaction_Simulation/solution.py) |
| **27** | Advanced Numeric Pattern Generator | Pattern generation, nested loops, input validation, alignment | [Case Study 27](./Case_Study_27_Advanced_Numeric_Pattern_Generator/README.md) | [solution.py](./Case_Study_27_Advanced_Numeric_Pattern_Generator/solution.py) |
| **29** | Password Policy Validation Engine | Strings, character scanning, repetition & substring rules | [Case Study 29](./Case_Study_29_Password_Policy_Validation_Engine/README.md) | [solution.py](./Case_Study_29_Password_Policy_Validation_Engine/solution.py) |
| **35** | Text Compression Using Character Runs | String traversal, run-length tuples, length comparison | [Case Study 35](./Case_Study_35_Text_Compression_Using_Character_Runs/README.md) | [solution.py](./Case_Study_35_Text_Compression_Using_Character_Runs/solution.py) |
| **42** | Student Marks Matrix Analysis | Nested lists, row/column aggregation, tie handling | [Case Study 42](./Case_Study_42_Student_Marks_Matrix_Analysis/README.md) | [solution.py](./Case_Study_42_Student_Marks_Matrix_Analysis/solution.py) |
| **48** | Tuple-Based Employee Shift Conflict Detection | Tuples, time-interval arithmetic, pairwise nested loops | [Case Study 48](./Case_Study_48_Tuple_Based_Employee_Shift_Conflict_Detection/README.md) | [solution.py](./Case_Study_48_Tuple_Based_Employee_Shift_Conflict_Detection/solution.py) |
| **58** | Library Borrowing and Fine Reconciliation | Tuples, tuple unpacking, tiered fines, stock reconciliation | [Case Study 58](./Case_Study_58_Library_Borrowing_and_Fine_Reconciliation/README.md) | [solution.py](./Case_Study_58_Library_Borrowing_and_Fine_Reconciliation/solution.py) |
| **63** | Multi-Product Price Fluctuation Analysis | Lists, nested price lists, percentage volatility, flagging | [Case Study 63](./Case_Study_63_Multi_Product_Price_Fluctuation_Analysis/README.md) | [solution.py](./Case_Study_63_Multi_Product_Price_Fluctuation_Analysis/solution.py) |
| **70** | Multi-Stage Scholarship Shortlisting | Multi-stage filtering, manual tuple sorting, quota slicing | [Case Study 70](./Case_Study_70_Multi_Stage_Scholarship_Shortlisting/README.md) | [solution.py](./Case_Study_70_Multi_Stage_Scholarship_Shortlisting/solution.py) |

---

## How to Run Any Solution

Using Python 3.x:

```bash
cd Case_Study_02_Progressive_Electricity_Billing
python solution.py
```

Each script prompts you to choose **Mode 1** (preloaded sample dataset) or **Mode 2** (custom interactive input).
