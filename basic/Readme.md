# **Assignment 01: Personal Expense Tracker**



Beginner level

Python fundamentals

Console application



## **1. Project objective**

Build a command-line application that allows users to:

- Add expenses.
- View all expenses.
- Search expenses by category.
- Calculate total spending.
- Find the highest and lowest expenses.
- Delete an expense.
- Generate a spending summary.

You must build everything yourself.

**Restrictions:**

- No ChatGPT-generated code.
- No copying a complete solution from YouTube.
- No external libraries.
- Use Python's built-in features only.
- You can use Google to understand syntax.

## **2. Required Python concepts**

Every concept below must appear in your implementation.

| Python concept     | How you must use it                 |
| ------------------ | ----------------------------------- |
| Variables          | Store expense details               |
| Data types         | Strings, integers, floats, booleans |
| Operators          | Calculate totals and comparisons    |
| Strings            | Format expense descriptions         |
| Lists              | Store multiple expenses             |
| Dictionaries       | Represent individual expenses       |
| Tuples             | Store fixed category options        |
| Sets               | Get unique expense categories       |
| If-else            | Validate user choices               |
| For loops          | Iterate through expenses            |
| While loops        | Keep application running            |
| Functions          | Separate application operations     |
| Arguments          | Pass expense information            |
| Return             | Return calculations from functions  |
| List comprehension | Filter expenses                     |
| Exception handling | Handle invalid input                |
| File handling      | Save and load expenses              |
| OOP                | Create an Expense class             |

## **3. Application menu**

Your application should display something like this:

```
================================
       PERSONAL EXPENSE TRACKER
================================

1. Add Expense
2. View All Expenses
3. Search by Category
4. View Total Spending
5. Highest Expense
6. Lowest Expense
7. Spending Summary
8. Delete Expense
9. Exit

Enter your choice:
```

## **4. Functional requirements**

### **Feature 1: Add expense**

Ask the user for:

- Expense name
- Amount
- Category
- Date

Example:

```
Expense name: Lunch
Amount: 150
Category: Food
Date: 2026-12-03

Expense added successfully!
```

Each expense should be stored as a dictionary or an instance of your `Expense` class.

### **Feature 2: View all expenses**

Display all saved expenses.

Example:

```
ID   NAME       AMOUNT    CATEGORY
1    Lunch      150       Food
2    Petrol     500       Transport
3    Netflix    199       Entertainment
```

### **Feature 3: Search by category**

Ask for a category and display matching expenses.

You must use list comprehension here.

### **Feature 4: Total spending**

Calculate the sum of all expenses.

Example:

```
Total Expenses: 3
Total Spending: ₹849
```

### **Feature 5: Highest and lowest expense**

Find the most expensive and cheapest expense.

Handle the case where no expenses exist.

### **Feature 6: Spending summary**

Generate a report:

```
========= SUMMARY =========

Total Transactions: 3
Total Spending: ₹849

Category Breakdown:

Food: ₹150
Transport: ₹500
Entertainment: ₹199

Unique Categories:
{'Food', 'Transport', 'Entertainment'}
```

Use a set for unique categories.

### **Feature 7: Delete expense**

Ask for an expense ID and remove that record.

Handle invalid IDs.

### **Feature 8: File persistence**

When the application closes, expenses must remain saved.

When the application starts again, load previously saved expenses.

Use:

- `open()`
- `with`
- `try-except`
- `json` module (built-in)

### **Feature 9: OOP**

Create an `Expense` class.

It should have:

- `__init__()` constructor
- Expense properties
- A method to display expense information

Use objects when creating and managing expenses.

## **5. Suggested project structure**

```
expense_tracker/
│
├── main.py
├── expense.py
├── storage.py
├── expenses.json
└── README.md
```

Don't overcomplicate this. The purpose is to practise Python, not accidentally build another enterprise platform.

## **6. Bonus challenges**

Only attempt these after completing the required features.

- Prevent negative expense amounts.
- Validate date format.
- Add monthly spending reports.
- Set a monthly budget.
- Warn the user when the budget is exceeded.
- Sort expenses by amount.

# **7. Your evaluation criteria**

I'll evaluate your submitted code against this rubric.

| Area                              | Marks   |
| --------------------------------- | ------- |
| Variables and data types          | 5       |
| Lists, dictionaries, tuples, sets | 15      |
| Conditions and loops              | 10      |
| Functions and arguments           | 10      |
| List comprehension                | 5       |
| Exception handling                | 10      |
| File handling                     | 10      |
| OOP                               | 15      |
| Application functionality         | 15      |
| Code readability                  | 5       |
| **Total**                         | **100** |

## **8. Rules of this challenge**

1. Write the code yourself.
2. Don't ask me for the complete code.
3. If you get an error, debug it first.
4. If you're stuck, ask me for a hint, not the solution.
5. Submit your complete project for review.

## **Your first task**

Before writing any code, answer these three questions:

1. What data structure will you use to store multiple expenses?
2. Why would an individual expense be represented using a dictionary or an object?
3. How will you ensure that expenses remain available after restarting the program?

I want to see your thinking first.

**Your target: 100/100.** And I'll be strict about it. If your code works but you cannot explain why it works, you haven't mastered the concept yet. 😈