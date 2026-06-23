from pymongo import MongoClient


# ---------------- EXPENSE CLASS ----------------
class Expense:
    def __init__(self, description, amount, date):
        self.description = description
        self.amount = amount
        self.date = date

    def to_dict(self):
        return {
            "description": self.description,
            "amount": self.amount,
            "date": self.date
        }


# ---------------- TRACKER CLASS ----------------
class ExpenseTracker:
    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["expense_db"]
        self.collection = self.db["expenses"]

    # -------- ADD EXPENSE --------
    def add_expense(self):
        print("\n--- ADD EXPENSE ---")

        description = input("Enter description: ")
        amount = float(input("Enter amount: "))
        date = input("Enter date (YYYY-MM-DD): ")

        if amount <= 0:
            print("Amount must be positive!")
            return

        expense = Expense(description, amount, date)
        self.collection.insert_one(expense.to_dict())

        print("Expense added successfully!")

    # -------- VIEW ALL --------
    def view_all(self):
        print("\n--- ALL EXPENSES ---")

        expenses = self.collection.find()

        for exp in expenses:
            print(
                f"ID: {exp['_id']}\n"
                f"Description: {exp['description']}\n"
                f"Amount: {exp['amount']}\n"
                f"Date: {exp['date']}\n"
                "----------------------"
            )

    # -------- TOTAL EXPENSE --------
    def total_expense(self):
        print("\n--- TOTAL EXPENSE ---")

        total = 0

        for exp in self.collection.find():
            total += exp["amount"]

        print("Total spent:", total)

    # -------- DELETE EXPENSE --------
    def delete_expense(self):
        print("\n--- DELETE EXPENSE ---")

        expense_id = input("Enter ID to delete: ")

        result = self.collection.delete_one({"_id": expense_id})

        if result.deleted_count > 0:
            print("Expense deleted successfully!")
        else:
            print("Invalid ID or not found!")

    # -------- MENU --------
    def menu(self):
        while True:
            print("\n===== PERSONAL EXPENSE TRACKER =====")
            print("1. Add New Expense")
            print("2. View All Expenses")
            print("3. View Total Expenses")
            print("4. Delete an Expense")
            print("5. Exit")

            choice = input("Enter your option: ")

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_all()

            elif choice == "3":
                self.total_expense()

            elif choice == "4":
                self.delete_expense()

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid option")


# ---------------- RUN PROGRAM ----------------
if __name__ == "__main__":
    app = ExpenseTracker()
    app.menu()