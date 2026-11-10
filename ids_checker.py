import os

FILE_NAME = "ids.txt"


def load_ids():
    if not os.path.exists(FILE_NAME):
        return set()

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return {line.strip() for line in file if line.strip()}


def main():
    user_id = input("Enter Your ID: ").strip()
    saved_ids = load_ids()
    is_valid = user_id in saved_ids

    if is_valid:
        print(f"Result: True! {user_id} is a valid ID.")
    else:
        print(f"Result: False! {user_id} is not a valid ID.")


if __name__ == "__main__":
    main()