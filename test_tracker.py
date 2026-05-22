from main import User, FinanceTracker, MonthlyLimit


def test_add_expense():
    user = User("Test")
    tracker = FinanceTracker(user)

    tracker.add_expense("Food", 20, "Pizza")

    assert tracker.get_total_expenses() == 20


def test_remove_expense():
    user = User("Test")
    tracker = FinanceTracker(user)

    tracker.add_expense("Food", 20, "Pizza")
    tracker.remove_expense(0)

    assert tracker.get_total_expenses() == 0


def test_add_deposit():
    user = User("Test")
    tracker = FinanceTracker(user)

    tracker.add_deposit(100, "Salary")

    assert tracker.get_total_deposits() == 100


def test_balance():
    user = User("Test")
    tracker = FinanceTracker(user)

    tracker.add_deposit(200, "Salary")
    tracker.add_expense("Food", 50, "Pizza")

    assert tracker.get_balance() == 150


def test_limit():
    user = User("Test")
    tracker = FinanceTracker(user)

    tracker.set_limit(100, MonthlyLimit())

    tracker.add_expense("Games", 150, "Steam")

    assert tracker.get_total_expenses() == 150