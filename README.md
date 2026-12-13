# Personal Expense Tracker

A beginner-friendly Python Flask web application for recording income and expenses.

## Features
- Add income and expense transactions.
- Calculate total income, total expenses and current balance.
- Save transaction data in a local JSON file.
- Validate inputs and handle errors.
- Record application events with Python logging.
- Responsive layout for mobile and desktop screens.

## Technology
- Python 3
- Flask
- HTML and CSS
- JSON file storage
- Python logging

## Run locally
1. Install Python 3.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the app: `python app.py`
4. Open `http://127.0.0.1:5000` in a browser.

## Project structure
```text
expense_tracker/
├── app.py
├── storage.py
├── logger_config.py
├── requirements.txt
├── transactions.json
├── app.log
├── templates/
│   └── index.html
└── static/
    └── style.css
```

`transactions.json` and `app.log` are created automatically when needed.

## Notes
This is an educational capstone project. Data is stored in a local JSON file and is not designed for multiple users or sensitive financial records. Change `app.secret_key` before public deployment.
