class Expense():
    def __init__(self, expense_id, category, description, amount, date):
        self.expense_id = expense_id
        self.category = category
        self.description = description
        self.amount = amount
        self.date = date
    def __str__(self):
        return (
            f'Expense ID: {self.expense_id}\n'
            f'Category: {self.category}\n'
            f'Description: {self.description}\n'
            f'Amount: ₦{self.amount:,}\n'
            f'Date: {self.date}\n'
        )