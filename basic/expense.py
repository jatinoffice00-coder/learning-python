import json

from util import catch_errors, print_paginated

class Expense:
    def __init__(self, Storage):
        self.storage = Storage()

    @catch_errors
    def run(self, option):
        options_mapping = {
            1: self.add_expense,
            2: self.view_all_expenses,
            3: self.search_by_Category,
            4: self.view_total_spending,
            5: self.highest_expense,
            6: self.lowest_expense,
            7: self.spending_summary,
            8: self.delete_expense,
        }
        return options_mapping[option]()

    def get_feature_list(self):
        return [
            "Add Expense",
            "View All Expenses",
            "Search by Category",
            "View Total Spending",
            "Highest Expense",
            "Lowest Expense",
            "Spending Summary",
            "Delete Expense",
        ]

    @catch_errors
    def add_expense(self):
        expense_data = {
            "Expense name": "",
            "Amount": "",
            "Category": "",
            "Date": ""
        }
        print()

        for key in expense_data.keys():
            expense_data[key] = input(f"{key if key != "Date" else "Date (YYYY-MM-DD)"}: ")
            if not expense_data[key]:
                print(f"\nError: {key} is compulsor field")

        created_data = self.storage.add_data(expense_data)
        if "ID" in created_data:
            print("\nExpense added successfully!\n")
            return expense_data

        raise "something went wrong 'add_expense'"

    @catch_errors
    def view_all_expenses(self):
        data = self.storage.get_data()
        print_paginated(data, page_size=10)
        return data

    @catch_errors
    def search_by_Category(self):
        filter = input("Enter category name: ")
        data = self.storage.get_data(Category = filter)
        print_paginated(data, page_size=10)
        return data

    @catch_errors
    def view_total_spending(self):
        data = self.storage.get_data()
        print(f"Total Expenses: {data.shape[0]}")
        print(f"Total Spending: ₹{data["Amount"].sum()}")

        return data

    @catch_errors
    def highest_expense(self):
        data = self.storage.get_data()
        data = data[data["Amount"] == data["Amount"].max()]
        print(data)
        print()
        return data
    
    @catch_errors
    def lowest_expense(self):
        data = self.storage.get_data()
        data = data[data["Amount"] == data["Amount"].min()]
        print(data)
        print()
        return data

    @catch_errors
    def spending_summary(self):
        data = self.storage.get_data()
        unique_categories = set(data['Category'].unique().tolist())
        print("========= SUMMARY =========")
        print(f"\nTotal Expenses: {data.shape[0]}")
        print(f"Total Spending: ₹{data["Amount"].sum()}")
        print("\nCategory Breakdown:\n")
        for cat in unique_categories:
            print(f"{cat}: {data[data["Category"] == cat]["Amount"].sum()}")
        print("\nUnique Categories:")
        print(unique_categories)

        return data

    @catch_errors
    def delete_expense(self):
        id = int(input("Enter the expense id: "))
        data = self.storage.get_data()
        if id not in data["ID"].tolist():
            print(f"ID: {id} does not exists in the database")
            return
        deleted_data = self.storage.delete_expense_id(id)
        print("\nDeleted Data:")
        for key, value in deleted_data.items():
            print(f"    {key}: {value}")

        return deleted_data