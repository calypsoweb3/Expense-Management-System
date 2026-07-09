from datetime import datetime
from validators import string_validator, integer_validator, float_validator
from expense import Expense
class ExpenseTracker():
    def __init__(self):
        self.expenses = { }
        self.next_id = 1
    def add_expense(self):
        category = string_validator('Enter category: ')
        description = string_validator('Enter description:')
        amount = float_validator('Enter amount: ', 1, 1000000)
        date = datetime.now().strftime("%d-%m-%Y")
        expense = Expense(self.next_id, category, description, amount, date)
        self.expenses[self.next_id] = expense
        self.next_id += 1
        print('Expense record added successfully')
    def view_expense(self):
        if self.expenses == { }:
            print('No expenses recorded')
            return
        for expense in self.expenses.values():
            print(expense)
    def search_expense(self):
        expense_id = integer_validator('Enter expense ID to search: ', 1, 1000)
        if expense_id in self.expenses:
            expense = self.expenses[expense_id]
            print(expense)
        else:
            print('Expense record does not exist')
    def update_expense(self):
        expense_id = integer_validator('Enter expense ID to update: ', 1, 1000)
        if expense_id in self.expenses:
            expense = self.expenses[expense_id]
            category = string_validator('Enter new category: ')
            description = string_validator('Enter new description: ')
            amount = float_validator('Enter new amount: ', 1, 1000000)
            date = datetime.now().strftime("%d-%m-%Y")
            expense.category = category
            expense.description = description
            expense.amount = amount
            expense.date = date
            print('Expense record has been updated successfully')
            print(expense)
        else:
            print('Expense record does not exist')
    def total_expenses(self):
        if self.expenses == { }:
            print('No expenses were found')
            return
        total = 0
        for expense in self.expenses.values():
            total += expense.amount
        print(f'Total expenses: ₦{total:,.2f}')
    def total_expenses_by_category(self):
        if self.expenses == { }:
            print('No expenses were found')
            return
        category = string_validator('Enter the category: ')
        total = 0
        for expense in self.expenses.values():
            if expense.category.lower() == category.lower():
                total += expense.amount
            print(f'Total expenses for {category}: ₦{total:,.2f}') 
        for expense in self.expenses.values():
            if expense.category.lower() != category.lower():
                print(f'No expenses found for {category} category')
    def delete_expense(self):
        if self.expenses == { }:
            print('No expenses were found')
            return
        expense_id = integer_validator('Enter expense ID to delete: ',1,1000)
        if expense_id not in self.expenses:
            print('Expense ID does not exist')
            return
        expense = self.expenses[expense_id]
        print(expense)
        delete = string_validator('Do you want to delete this expense record (Yes/No): ').lower()
        if delete == 'yes':
            del self.expenses[expense_id]
            print('Expense record has been deleted successfully')
        elif delete == 'no':
            print('Delete cancelled')
        else:
            print('Invalid choice')
    def menu(self):
        print('---------------------------')
        print('WELCOME TO EXPENSE TRACKER')
        print('---------------------------')
        while True:
            print('1. Add Expense')
            print('2. View Expense')
            print('3. Search Expense')
            print('4. Update Expense')
            print('5. Total Expenses')
            print('6. Total Expenses by Category')
            print('7. Delete Expense')
            print('8. Exit')
            choice = integer_validator('What would you like to do today: ',1,8)
            if choice == 1:
                self.add_expense()
            elif choice == 2:
                self.view_expense()
            elif choice == 3:
                self.search_expense()
            elif choice == 4:
                self.update_expense()
            elif choice == 5:
                self.total_expenses()
            elif choice == 6:
                self.total_expenses_by_category()
            elif choice == 7:
                self.delete_expense()
            elif choice == 8:
                print('Goodbye')
                print('See you next time')
                break
            else:
                print('Invalid Choice')