import json
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

#Renamed global variable to CAPS_SNAKE_CASE(STOCK_DATA) to satisfy Pylint C0103.
STOCK_DATA = {}


def add_item(item: str, qty: int, item_logs=None):
    if item_logs is None:
        item_logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning(f"Invalid input types for adding item: {item}, {qty}")
        return

    if not item:
        return

    item = item.lower()
    # Updated reference
    STOCK_DATA[item] = STOCK_DATA.get(item, 0) + qty

    item_logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item: str, qty: int):
    try:
        if not isinstance(item, str) or not isinstance(qty, int) or qty <= 0:
            logging.error(f"Invalid input for removing item: {item}, {qty}")
            return

        item = item.lower()
        # Updated reference
        STOCK_DATA[item] -= qty

        # Updated reference
        if STOCK_DATA[item] <= 0:
            logging.info(f"Item removed from inventory: {item}")
            del STOCK_DATA[item]
    except KeyError:
        logging.warning(f"Attempted to remove non-existent item: {item}")
    except Exception as e:
        logging.error(f"An unexpected error occurred during item removal: {e}")


def get_qty(item: str) -> int:
    if not isinstance(item, str):
        return 0
    # Updated reference
    return STOCK_DATA.get(item.lower(), 0)


def load_data(file="inventory.json"):
    try:
        with open(file, "r", encoding="utf-8") as f:
            # Updated global declaration
            global STOCK_DATA
            # Updated reference
            STOCK_DATA = json.loads(f.read())
        logging.info("Data loaded successfully.")
    except FileNotFoundError:
        logging.warning(f"Inventory file not found: {file}. Starting with empty inventory.")
    except json.JSONDecodeError:
        logging.error(f"Error decoding JSON from file: {file}.")


def save_data(file="inventory.json"):
    try:
        with open(file, "w", encoding="utf-8") as f:
            # Updated reference
            f.write(json.dumps(STOCK_DATA, indent=4))
        logging.info("Data saved successfully.")
    except IOError as e:
        logging.error(f"Error saving data to file: {e}")


def print_data():
    """
    Prints the current inventory report to the console.
    """
    print("\nItems Report")
    # Updated reference
    for item, qty in STOCK_DATA.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold: int = 5) -> list:
    result = []
    # Updated reference
    for item, qty in STOCK_DATA.items():
        if qty < threshold:
            result.append(item)
    return result


def execute_unsafe_code():
    pass


def main():
    add_item("apple", 10)
    add_item("banana", 3)
    add_item("banana", -2)

    remove_item("apple", 3)
    remove_item("orange", 1)

    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items (threshold 5): {check_low_items()}")

    save_data()
    load_data()
    print_data()
    execute_unsafe_code()


if __name__ == "__main__":
    main()