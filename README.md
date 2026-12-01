# Group Expense Settlement System

## 1. Project Overview

This is a Python-based group expense settlement application designed to simplify the process of managing shared expenses among multiple people.

When people travel, eat, or participate in group activities together, calculating individual expenses and determining who should pay whom can become complicated.

this system solves this problem by providing flexible expense-splitting methods, automatic balance calculation, and a greedy settlement algorithm that reduces unnecessary transactions.

## 2. Project Objectives

- Simplify group expense management.
- Support multiple expense-splitting methods.
- Automatically calculate individual financial balances.
- Reduce unnecessary money transfers.
- Provide an intuitive graphical user interface.
- Apply object-oriented programming to a practical real-world problem.

## 3. Target Users

- Friends traveling together
- University students
- Clubs and organizations
- Roommates
- Groups sharing common expenses

## 4. Key Features

### Group and Member Management

Users can create groups and register multiple members within each group.

### Equal Split

Expenses are divided equally among all group members. Any remaining won caused by indivisible amounts is distributed among participants without losing money through rounding.

### Custom Split

Users can manually assign different expense amounts to individual members.

### Selected-Member Split

Expenses can be divided among selected participants rather than all group members.

### Automatic Balance Calculation

The system calculates each member's net balance based on the total amount paid and the total amount owed.

- Positive balance: The member should receive money.
- Negative balance: The member should pay money.
- Zero balance: The member is fully settled.

### Greedy Settlement Algorithm

The system generates a simplified list of transactions by matching debtors and creditors.

Instead of settling every expense individually, SplitMate combines all expenses and calculates the final transfers.

### Data Storage

Group information, members, expenses, and individual shares can be saved and loaded using JSON files.

### Input Validation

The backend prevents invalid inputs, including duplicate member names, invalid expense amounts, unregistered participants, and incorrect custom-share totals.

## 5. System Architecture

SplitMate uses object-oriented programming (OOP) to organize its backend logic and separate it from the graphical user interface.

The backend consists of two main classes.

| Class | Responsibility |
|---|---|
| Expense | Stores the expense title, payer, total amount, and individual shares. |
| SplitMate | Manages members, expenses, balance calculations, settlement transactions, and JSON storage. |

### Main Backend Methods

| Method | Description |
|---|---|
| add_member() | Registers a new group member. |
| equal_shares() | Calculates equal expense shares. |
| add_equal_expense() | Records an equally divided expense. |
| add_custom_expense() | Records an expense with customized shares. |
| calculate_balances() | Calculates each member's net balance. |
| calculate_transfers() | Generates settlement transactions using a greedy algorithm. |
| save() | Saves group data to a JSON file. |
| load() | Loads group data from a JSON file. |

### Application Workflow

1. Create a group.
2. Register group members.
3. Enter expense information.
4. Select an expense-splitting method.
5. Calculate individual shares.
6. Calculate each member's net balance.
7. Generate settlement transactions.
8. Display or save the results.

## 6. Settlement Algorithm

SplitMate uses a greedy algorithm to reduce unnecessary financial transactions.

The algorithm follows these steps:

1. Calculate the net balance of every group member.
2. Identify the member with the largest debt.
3. Identify the member with the largest credit.
4. Calculate the transfer amount as the smaller of the debt and credit.
5. Update the balances of both members.
6. Repeat until all balances become zero.

This approach simplifies settlement by combining multiple expenses into a smaller set of transactions. It does not necessarily guarantee the globally minimum number of transactions in every possible case.

## 7. Usage Example

Suppose three friends, Alice, Bob, and Charlie, are traveling together.

### Recorded Expenses

| Expense | Payer | Amount (KRW) | Split Type |
|---|---|---:|---|
| Dinner | Alice | 90,000 | Equal |
| Taxi | Bob | 20,000 | Selected |
| Accommodation | Charlie | 120,000 | Custom |

Dinner is divided equally among all three members. Taxi expenses are shared equally between Bob and Charlie. Accommodation expenses are divided into 50,000 KRW for Alice, 40,000 KRW for Bob, and 30,000 KRW for Charlie.

### Calculated Balances

| Member | Net Balance (KRW) |
|---|---:|
| Alice | +10,000 |
| Bob | -60,000 |
| Charlie | +50,000 |

### Final Settlement

| Sender | Receiver | Amount (KRW) |
|---|---|---:|
| Bob | Charlie | 50,000 |
| Bob | Alice | 10,000 |

All outstanding balances are settled through two transactions.

## 8. Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Greedy Algorithm
- JSON
- Dataclasses
- Pathlib
- Tempfile
- Graphical User Interface
- Git and GitHub

## 9. Project Structure

```text
group-expense-settlement-system/
├── main.py
├── gui.py
├── README.md
├── requirements.txt
├── .gitignore
├── examples/
│   └── sample_group.json
├── screenshots/
│   ├── dashboard.png
│   ├── expense_entry.png
│   └── settlement.png
└── docs/
    ├── architecture.png
    └── settlement_algorithm.png
```

- `main.py`: Core backend logic and settlement algorithm.
- `gui.py`: Graphical user interface and backend integration.
- `requirements.txt`: External Python dependencies, if required.
- `examples/`: Sample group expense data.
- `screenshots/`: Application screenshots.
- `docs/`: System architecture and algorithm documentation.

## 10. Installation

Python 3.10 or later is recommended.

Clone the repository:

```bash
git clone https://github.com/SNUstat/group-expense-settlement-system.git
```

Navigate to the project directory:

```bash
cd group-expense-settlement-system
```

If external GUI libraries are required, install the dependencies:

```bash
pip install -r requirements.txt
```

The backend uses only Python standard libraries and does not require additional packages.

## 11. How to Run

Run the application using the following command:

```bash
python gui.py
```

After launching the application, create a group, register members, add expenses, and calculate the final settlement.

## 12. Screenshots

### Group Dashboard

Screenshots will be added after GUI integration.

### Expense Entry

Screenshots will be added after GUI integration.

### Settlement Results

Screenshots will be added after GUI integration.

## 13. Team Contributions

### Backend Development

- Object-oriented system design
- Group and member management
- Expense-splitting logic
- Balance calculation
- Greedy settlement algorithm
- JSON-based data management
- Input validation

### Frontend Development

- Graphical user interface design
- User interaction and input forms
- Backend integration
- Display of settlement results

### Collaborative Work

- System integration
- Application testing
- Project documentation
- Final project submission

## 14. Future Improvements

- Expense history editing and deletion
- Multiple-group management
- Percentage-based expense splitting
- Multi-currency support
- Expense statistics and visualization
- Exporting settlement results to CSV files

## 15. Conclusion

SplitMate demonstrates how object-oriented programming, data management, and greedy algorithms can be applied to solve a practical everyday problem.

By combining flexible expense splitting with automated settlement calculation, SplitMate makes group expense management more convenient and efficient.
