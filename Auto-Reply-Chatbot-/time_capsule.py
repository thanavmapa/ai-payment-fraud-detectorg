import math
import os
import time

FILE_NAME = "time_capsule.txt"


def ask_seconds():
    while True:
        try:
            seconds = float(input("Enter unlock time in seconds: "))
        except ValueError:
            seconds = -1
        if seconds >= 0 and math.isfinite(seconds):
            return seconds
        print("Please type a number, like 60.")


def save_message():
    if os.path.exists(FILE_NAME):
        answer = input("You already have a saved message. Replace it? (y/n): ")
        if answer.strip().lower() != "y":
            print("Kept your old message.")
            return

    message = input("Enter your secret message: ")
    seconds = ask_seconds()

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write(f"{time.time() + seconds}\n{message}")

    print(f"Your message is locked! Come back in {seconds:g} seconds.")


def read_message():
    if not os.path.exists(FILE_NAME):
        print("No time capsule found!")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        first_line, _, message = file.read().partition("\n")

    try:
        unlock_time = float(first_line)
    except ValueError:
        print(f"{FILE_NAME} is damaged and can't be read.")
        return

    seconds_left = unlock_time - time.time()
    if seconds_left > 0:
        print(f"The message is still locked! Wait {math.ceil(seconds_left)} more seconds.")
        return

    print(f"Your message: {message}")
    os.remove(FILE_NAME)  # Delete after reading


def main():
    while True:
        print("\n1. Write a new message\n2. Read message\n3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            save_message()
        elif choice == "2":
            read_message()
        elif choice == "3":
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
