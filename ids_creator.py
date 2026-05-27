import os
import random
import string

FILE_NAME = "numbers.txt"

def generate_id():
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=8))

for i in range(8):
    random_id = generate_id()
    print(f"Generated ID: {random_id}")
    exist = False
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            saved_ids = file.read().splitlines()
        if random_id in saved_ids:
            exist = True
        else: 
            with open(FILE_NAME, "a") as file:
                file.write(f"{random_id}\n")