import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("transactions.json")

def load_transactions():
    """Load saved transactions; return an empty list if no data exists yet."""
    try:
        if not DATA_FILE.exists():
            return []
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []

def save_transactions(transactions):
    """Save transactions as JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(transactions, file, indent=4)
