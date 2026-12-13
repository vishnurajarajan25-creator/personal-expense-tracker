import logging
from pathlib import Path

def get_logger():
    log_file = Path(__file__).with_name("app.log")
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger("expense_tracker")
