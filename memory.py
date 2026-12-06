
import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    """Load saved conversation memory."""

    if not os.path.exists(MEMORY_FILE):
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_memory(customer_name, role, message):
    """Save a customer conversation."""

    memory = load_memory()

    if customer_name not in memory:
        memory[customer_name] = []

    memory[customer_name].append({
        "role": role,
        "message": message
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4, ensure_ascii=False)


def get_customer_memory(customer_name):
    """Retrieve previous conversations."""

    memory = load_memory()

    return memory.get(customer_name, [])


def clear_customer_memory(customer_name):
    """Clear a customer's conversation memory."""

    memory = load_memory()

    if customer_name in memory:
        del memory[customer_name]

        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(memory, file, indent=4, ensure_ascii=False)
