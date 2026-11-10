import os
import random
import string

FILE_NAME = "ids.txt"


def load_existing_ids():
    if not os.path.exists(FILE_NAME):
        return set()

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return {line.strip() for line in file if line.strip()}


def generate_id(existing_ids):
    while True:
        random_id = "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
        if random_id not in existing_ids:
            return random_id


def save_id(random_id):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{random_id}\n")


def main():
    existing_ids = load_existing_ids()

    for _ in range(8):
        random_id = generate_id(existing_ids)
        print(f"Generated ID: {random_id}")
        save_id(random_id)
        existing_ids.add(random_id)


if __name__ == "__main__":
    main()