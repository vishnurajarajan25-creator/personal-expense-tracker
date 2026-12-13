# Learning Notes – Personal Expense Tracker

## 1. Project objective
Build a small web application that records income and expenses and calculates the remaining balance.

## 2. Python concepts used
- Variables and lists store transaction information.
- Dictionaries represent individual transactions.
- Functions separate tasks into reusable blocks.
- `if` statements validate transaction types and amounts.
- `try` / `except` handles invalid user input and file errors.
- List comprehensions and `sum()` calculate totals.
- `json` stores transactions between visits.
- `logging` records useful application events.

## 3. Application flow
1. The user opens the home page.
2. Flask displays the saved transactions and totals.
3. The user submits a category, amount and transaction type.
4. The app validates the input.
5. The transaction is saved to `transactions.json`.
6. The page refreshes and displays updated totals.

## 4. Testing checklist
- Add an income transaction.
- Add an expense transaction.
- Check that balance equals income minus expenses.
- Try an empty category.
- Try zero or a negative amount.
- Try a non-numeric amount.
- Refresh the page and confirm transactions remain.

## 5. Limitations
The project uses a JSON file rather than a database. It is intended for learning and demonstration, not confidential financial data.
