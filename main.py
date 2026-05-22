import csv
from datetime import datetime


class Transaction:
    def __init__(self, amount, description):
        self._amount = amount
        self._description = description
        self._date = datetime.now()

    def display_info(self):
        print(
            f"{self._amount} EUR | "
            f"{self._description} | "
            f"{self._date.strftime('%Y-%m-%d %H:%M')}"
        )


class Expense(Transaction):
    def __init__(self, category, amount, description):
        super().__init__(amount, description)
        self._category = category

    def display_info(self):
        print(
            f"Expense | {self._category} | "
            f"{self._amount} EUR | "
            f"{self._description} | "
            f"{self._date.strftime('%Y-%m-%d %H:%M')}"
        )


class Deposit(Transaction):
    def __init__(self, user, amount, description):
        super().__init__(amount, description)
        self._user = user

    def display_info(self):
        print(
            f"Deposit | {self._user.get_name()} | "
            f"{self._amount} EUR | "
            f"{self._description} | "
            f"{self._date.strftime('%Y-%m-%d %H:%M')}"
        )


class User:
    def __init__(self, name):
        self._name = name

    def get_name(self):
        return self._name


class LimitStrategy:
    def check_limit(self, total, limit):
        return total <= limit

    def get_name(self):
        return "General limit"


class DailyLimit(LimitStrategy):
    def get_name(self):
        return "Daily limit"


class WeeklyLimit(LimitStrategy):
    def get_name(self):
        return "Weekly limit"


class MonthlyLimit(LimitStrategy):
    def get_name(self):
        return "Monthly limit"


class FinanceTracker:
    def __init__(self, user):
        self._user = user
        self._expenses = []
        self._deposits = []
        self._limit = 0
        self._strategy = None

    def set_limit(self, limit, strategy):
        if limit <= 0:
            print("Limit must be positive")
            return

        self._limit = limit
        self._strategy = strategy
        print(strategy.get_name(), "set to", limit, "EUR")

    def add_expense(self, category, amount, description):
        if amount <= 0:
            print("Amount must be positive")
            return

        expense = Expense(category, amount, description)
        self._expenses.append(expense)

        print("Expense added")

        if self._strategy is not None:
            total = self.get_total_expenses()

            if not self._strategy.check_limit(total, self._limit):
                print("Warning: expense limit exceeded!")

    def remove_expense(self, index):
        if 0 <= index < len(self._expenses):
            del self._expenses[index]
            print("Expense removed")
        else:
            print("Invalid index")

    def add_deposit(self, amount, description):
        if amount <= 0:
            print("Deposit must be positive")
            return

        deposit = Deposit(self._user, amount, description)
        self._deposits.append(deposit)

        print("Deposit added")

    def get_total_expenses(self):
        total = 0

        for expense in self._expenses:
            total += expense._amount

        return total

    def get_total_deposits(self):
        total = 0

        for deposit in self._deposits:
            total += deposit._amount

        return total

    def get_balance(self):
        return self.get_total_deposits() - self.get_total_expenses()

    def show_expenses(self):
        if len(self._expenses) == 0:
            print("No expenses")
            return

        for i, expense in enumerate(self._expenses):
            print(f"{i}. ", end="")
            expense.display_info()

        print("Total expenses:", self.get_total_expenses(), "EUR")

    def show_deposits(self):
        if len(self._deposits) == 0:
            print("No deposits")
            return

        for deposit in self._deposits:
            deposit.display_info()

        print("Total deposits:", self.get_total_deposits(), "EUR")

    def show_summary(self):
        print("\nSummary for:", self._user.get_name())
        print("Deposits:", self.get_total_deposits(), "EUR")
        print("Expenses:", self.get_total_expenses(), "EUR")
        print("Balance:", self.get_balance(), "EUR")

    def save_to_file(self, filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(
                ["Type", "Name", "Category", "Amount", "Description", "Date"]
            )

            for expense in self._expenses:
                writer.writerow([
                    "Expense",
                    self._user.get_name(),
                    expense._category,
                    expense._amount,
                    expense._description,
                    expense._date.strftime("%Y-%m-%d %H:%M")
                ])

            for deposit in self._deposits:
                writer.writerow([
                    "Deposit",
                    self._user.get_name(),
                    "",
                    deposit._amount,
                    deposit._description,
                    deposit._date.strftime("%Y-%m-%d %H:%M")
                ])

        print("Data saved to file")

    def load_from_file(self, filename):
        try:
            with open(filename, "r") as file:
                reader = csv.reader(file)
                next(reader)

                self._expenses = []
                self._deposits = []

                for row in reader:
                    transaction_type = row[0]
                    category = row[2]
                    amount = float(row[3])
                    description = row[4]

                    if transaction_type == "Expense":
                        self._expenses.append(
                            Expense(category, amount, description)
                        )

                    elif transaction_type == "Deposit":
                        self._deposits.append(
                            Deposit(self._user, amount, description)
                        )

            print("Data loaded from file")

        except FileNotFoundError:
            print("File not found")


class GroupDeposit:
    def __init__(self):
        self._deposits = {}

    def add_deposit(self, user, amount):
        if amount <= 0:
            print("Deposit must be positive")
            return

        name = user.get_name()

        if name not in self._deposits:
            self._deposits[name] = 0

        self._deposits[name] += amount
        print("Group deposit added for", name)

    def show_deposits(self):
        if len(self._deposits) == 0:
            print("No group deposits")
            return

        print("\nGroup deposits:")
        for name, amount in self._deposits.items():
            print(name + ":", amount, "EUR")


# demo

user1 = User("Pijus")
user2 = User("Anna")

tracker = FinanceTracker(user1)

tracker.set_limit(100, MonthlyLimit())

tracker.add_deposit(300, "Salary")
tracker.add_expense("Food", 25, "Pizza")
tracker.add_expense("Transport", 15, "Bus ticket")
tracker.add_expense("Games", 70, "Steam game")

print()
tracker.show_expenses()

print()
tracker.show_deposits()

tracker.show_summary()

print("\nRemoving expense:")
tracker.remove_expense(1)
tracker.show_expenses()
tracker.show_summary()

print("\nSaving and loading:")
tracker.save_to_file("finance_data.csv")
tracker.load_from_file("finance_data.csv")
tracker.show_summary()

group = GroupDeposit()
group.add_deposit(user1, 100)
group.add_deposit(user2, 50)
group.add_deposit(user1, 25)
group.show_deposits()