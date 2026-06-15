"""
error_handling_notes.py
Comprehensive, well-commented Python notes and examples on error handling.
Covers:
 1. Types of errors and exceptions
 2. Using try, except, else, finally
 3. Raising exceptions
 4. Creating custom exceptions
 5. Assignment solution: implementing error handling in a given snippet
Also includes real-life examples and a small pandas DataFrame example.

Run: python /tmp/error_handling_notes.py

Notes:
 - The examples are written to be clear for beginners and non-coders.
 - Sections are grouped into functions so you can import and run specific demos.
 - The pandas example is optional — install pandas with `pip install pandas` if you want to run it.
"""

from typing import List, Tuple, Optional

# ---------- 1. Types of Errors and Exceptions ----------
# Short descriptions and small examples for each common error type.

# Note: Syntax errors happen before runtime and can't be "caught" by try/except.
# We'll present runtime examples that raise common exceptions.

# ---------- 2. Using try, except, finally, else ----------

def demo_try_except_finally():
    """Demonstrate try/except/else/finally with simple input conversions.

    This function shows how to catch different exception types and keep the
    program running instead of crashing.
    """
    examples = ["10", "0", "hello"]
    for text in examples:
        print("\nInput text:", text)
        try:
            # May raise ValueError when conversion fails
            x = int(text)
            print("Converted to int:", x)
            # May raise ZeroDivisionError
            result = 100 / x
        except ValueError as ve:
            print("Caught ValueError — bad number:", ve)
        except ZeroDivisionError as zde:
            print("Caught ZeroDivisionError — division by zero:", zde)
        else:
            # Runs only if no exception in the try block
            print("Division result:", result)
        finally:
            # Always runs — good for cleanup
            print("Done processing this input.")


# ---------- 3. Raising Exceptions ----------

def check_age(age: int) -> None:
    """Raise a ValueError if age is invalid.

    Real-life example: validating a user's age when registering on a website.
    """
    if age < 0:
        # Stop execution and signal that the input is invalid
        raise ValueError("Age cannot be negative")
    if age > 150:
        # Another sanity check
        raise ValueError("Age seems unrealistic")
    print(f"Age {age} looks valid")


# ---------- 4. Creating Custom Exceptions ----------

class InvalidAgeError(ValueError):
    """Custom exception when age validation fails in a domain-specific way."""
    pass

class InsufficientFundsError(Exception):
    """Raised when a banking transaction would overdraw an account."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Insufficient funds: balance={balance}, amount={amount}")


def withdraw(balance: float, amount: float) -> float:
    """Simulate a bank withdrawal, raising a domain-specific error.

    Real-life scenario: withdrawing from an account should prevent overdraft.
    """
    if amount < 0:
        raise ValueError("Withdrawal amount must be positive")
    if amount > balance:
        # Domain-specific custom exception
        raise InsufficientFundsError(balance, amount)
    balance -= amount
    return balance


# ---------- 5. Assignment: Implement error handling in given code snippet ----------

def sum_strings_with_error_handling(data: List[str]) -> Tuple[int, List[str]]:
    """Convert a list of strings to ints, sum valid values, and record skipped items.

    Returns a tuple (total_sum, skipped_values).
    This mirrors the assignment requirements: continue on errors, report skipped.
    """
    total = 0
    skipped: List[str] = []
    for value in data:
        try:
            number = int(value)
            total += number
        except ValueError:
            # Do not crash; record the bad value and continue
            skipped.append(value)
    return total, skipped


# ---------- Real-life DataFrame example (optional) ----------

def pandas_demo():
    """Demonstrate error handling with a small pandas DataFrame.

    Shows validating columns and handling missing or bad data.
    Requires `pandas` to be installed.
    """
    try:
        import pandas as pd
    except ImportError:
        print("pandas is not installed. Run: pip install pandas")
        return

    # Create a small table of student scores — some entries are invalid/missing
    df = pd.DataFrame({
        "student": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "score": [95, "88", None, "eighty", 76]
    })

    print("\nInitial DataFrame:\n", df)

    # Strategy: attempt to convert `score` to numeric and report rows that failed
    try:
        df["score_numeric"] = pd.to_numeric(df["score"], errors="coerce")
    except Exception as e:
        print("Unexpected error converting column:", e)
        return

    # Rows where conversion failed become NaN
    failed_rows = df[df["score_numeric"].isna()]
    if not failed_rows.empty:
        print("\nRows with invalid or missing scores:")
        print(failed_rows)

    # Fill missing or invalid scores with a default (for example, 0) and compute average
    df["score_filled"] = df["score_numeric"].fillna(0)
    average_score = df["score_filled"].mean()
    print("\nCleaned DataFrame:\n", df)
    print(f"Average score (invalid -> 0): {average_score:.2f}")


# ---------- Additional examples and explanations ----------

def demo_common_exceptions():
    """Run small examples that raise common exceptions and show how to catch them."""
    # IndexError
    try:
        arr = [1, 2, 3]
        print(arr[10])
    except IndexError as ie:
        print("IndexError caught:", ie)

    # KeyError
    try:
        d = {"a": 1}
        print(d["b"])
    except KeyError as ke:
        print("KeyError caught:", ke)

    # TypeError
    try:
        print('2' + 3)  # invalid: cannot add str and int
    except TypeError as te:
        print("TypeError caught:", te)

    # FileNotFoundError
    try:
        with open("this_file_does_not_exist.txt", "r") as f:
            f.read()
    except FileNotFoundError as fe:
        print("FileNotFoundError caught — missing file:", fe)


# ---------- Putting it all together: demonstration runner ----------

def main():
    print("=== Demo: try/except/else/finally ===")
    demo_try_except_finally()

    print("\n=== Demo: raising and custom exceptions ===")
    try:
        check_age(30)
        check_age(-5)
    except ValueError as e:
        print("Validation error caught:", e)

    print("\n=== Demo: custom InsufficientFundsError ===")
    try:
        balance = 100.0
        print("Starting balance:", balance)
        balance = withdraw(balance, 30)
        print("Balance after withdrawal:", balance)
        # This will raise InsufficientFundsError
        balance = withdraw(balance, 1000)
    except InsufficientFundsError as ie:
        print("Transaction failed:", ie)

    print("\n=== Assignment solution: summing strings safely ===")
    data = ["12", "7", "hello", "3"]
    total, skipped = sum_strings_with_error_handling(data)
    print(f"Total of valid numbers: {total}")
    print("Skipped values:", skipped)

    print("\n=== Demo: common exceptions ===")
    demo_common_exceptions()

    print("\n=== Optional: pandas DataFrame demo ===")
    pandas_demo()


if __name__ == "__main__":
    main()
