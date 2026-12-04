from storage import Storage
from expense import Expense
from util import catch_errors

@catch_errors
def main():
    expense = Expense(Storage)
    exit_number = len(expense.get_feature_list()) + 1
    for i, item in enumerate(expense.get_feature_list()):
        print(f"{i + 1}. {item}")
    print(f"{exit_number}. Exit ")
    while True:
        for attempt in range(3):
            option = input("\nEnter your choice: ")

            if option.isdigit() and 1 <= int(option) <= exit_number:
                option = int(option)
                break

            if option == exit_number:
                return
            
            print("Error: Invalid option. Enter a number between 1 and 9.")

        else:
            print("\nMaximum attempts reached.")
            return

        value = expense.run(option=option)
        print()
        print("="*80)

    return
    

if __name__ == "__main__":
    print("=" * 80)
    print("                             PERSONAL EXPENSE TRACKER")
    print("=" * 80)
    print()

    main()


    