import os
import random

# The name of our text file
FILE_NAME = "numbers.txt"

# 1. Generate a random number
ids = input("Enter Your ID: ")

# 2. CHECK: See if the number is already in the file
exists = False

# We check if the file exists first so Python doesn't crash
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        # Read all lines, strip out extra spaces/newlines, and put them in a list
        saved_numbers = file.read().splitlines()

    # Check if our random number (as a string) is in that list
    if str(ids) in saved_numbers:
        exists = True

# 3. DECIDE: If it exists, say True. If not, say False.
if exists:
    print(f"Result: True! {ids} is a valid ID.")
else:
    print(f"Result: False! {ids} is not a valid ID.")