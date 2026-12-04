import functools
from tabulate import tabulate

def catch_errors(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Error in '{func.__name__}': {e}")
            raise
    return wrapper

def print_paginated(df, page_size=10):
    total_rows = len(df)
    if total_rows == 0:
        print("DataFrame is empty.")
        return

    cols = ["ID"] + [col for col in df.columns if col != "ID"]
    df = df[cols]

    for start in range(0, total_rows, page_size):
        end = min(start + page_size, total_rows)
        
        # tablefmt="simple" or "grid" or "psql" adds nice horizontal spacing
        print(tabulate(df.iloc[start:end], headers="keys", tablefmt="psql", showindex=False))

        if end < total_rows:
            user_input = input("\nPress Enter for next 10 rows (or 'q' to quit): ").strip().lower()
            if user_input == "q":
                break
