# Finance Tracking Application

## Introduction

### What is this application?

This project is a Finance Tracking Application created using Python and Object-Oriented Programming (OOP) principles.

The program allows users to:
- Track expenses
- Add and remove expenses
- Add deposits
- View expense and deposit history
- Save data to CSV file
- Load data from CSV file
- Set spending limits
- Handle group deposits for multiple users

---

## How to run the program

1. Install Python
2. Open terminal or VS Code
3. Run:

```bash
python main.py
```

---

## How to use the program

The program already contains demo examples in `main.py`.

You can:
- Add expenses
- Remove expenses
- Add deposits
- View summaries
- Save data to file
- Load data from file

---

# Body / Analysis

## OOP Principles

### Encapsulation

Encapsulation is used by making attributes private with `_`.

Example:

```python
self._amount
self._expenses
```

Private attributes help protect data from direct modification.

---

### Inheritance

Inheritance is used with the `Transaction` class.

Example:

```python
class Expense(Transaction)
class Deposit(Transaction)
```

Both classes inherit common attributes and methods from `Transaction`.

---

### Polymorphism

Polymorphism is used with the `display_info()` method.

Different classes implement the same method differently.

Example:

```python
expense.display_info()
deposit.display_info()
```

The same method produces different output depending on object type.

---

### Abstraction

Abstraction is used through classes such as:
- `LimitStrategy`
- `FinanceTracker`

The user interacts with simple methods without needing to understand internal implementation.

---

## Composition and Aggregation

### Composition

Composition is used in `FinanceTracker`.

Example:

```python
self._expenses = []
self._deposits = []
```

Expenses and deposits exist as part of the tracker.

---

### Aggregation

Aggregation is used with `User`.

Example:

```python
tracker = FinanceTracker(user1)
```

The tracker uses the user object, but the user can exist independently.

---

## Design Pattern

### Strategy Pattern

The project uses the Strategy Pattern for spending limits.

Classes:
- `DailyLimit`
- `WeeklyLimit`
- `MonthlyLimit`

Example:

```python
tracker.set_limit(100, MonthlyLimit())
```

Different strategies can be used without changing the main tracker code.

---

## File Reading and Writing

The program supports CSV file saving and loading.

Methods:
- `save_to_file()`
- `load_from_file()`

The data is stored inside:

```text
finance_data.csv
```

---

# Results

The application successfully:
- Tracks expenses
- Tracks deposits
- Calculates balance
- Saves and loads CSV files
- Uses OOP principles
- Uses Strategy design pattern

Challenges:
- Understanding OOP relationships
- Implementing CSV file operations
- Organizing classes correctly

---

# Conclusions

The project successfully demonstrates Object-Oriented Programming principles in Python.

The application can track financial data, manage expenses, and store information in files.

Future improvements could include:
- Graphical user interface
- Database support
- Better limit calculations
- User login system
- Charts and statistics

The project helped improve understanding of:
- OOP
- Design patterns
- File handling
- Python programming

---

# Resources

- Python documentation
- CSV documentation
- OOP lecture material
- VS Code