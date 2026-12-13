from flask import Flask, render_template, request, redirect, url_for, flash
from storage import load_transactions, save_transactions
from logger_config import get_logger

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
logger = get_logger()

@app.route("/", methods=["GET", "POST"])
def index():
    transactions = load_transactions()

    if request.method == "POST":
        category = request.form.get("category", "").strip()
        amount_text = request.form.get("amount", "").strip()
        transaction_type = request.form.get("transaction_type", "").strip()

        try:
            amount = float(amount_text)
            if not category:
                raise ValueError("Please enter a category.")
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
            if transaction_type not in ("income", "expense"):
                raise ValueError("Choose income or expense.")

            transactions.append({
                "category": category,
                "amount": round(amount, 2),
                "type": transaction_type
            })
            save_transactions(transactions)
            logger.info("Added %s transaction: %s", transaction_type, category)
            flash("Transaction added successfully!", "success")
            return redirect(url_for("index"))
        except ValueError as error:
            logger.warning("Invalid transaction input: %s", error)
            flash(str(error) or "Enter a valid amount.", "error")
        except Exception:
            logger.exception("Unexpected error while adding transaction")
            flash("Something went wrong. Please try again.", "error")

    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expenses = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = income - expenses

    return render_template(
        "index.html",
        transactions=transactions,
        income=income,
        expenses=expenses,
        balance=balance
    )

if __name__ == "__main__":
    app.run(debug=True)
