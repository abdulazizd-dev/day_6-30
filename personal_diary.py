import json
import os

FILE = "diary.json"

def load_diary():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_diary(entries):
    with open(FILE, "w") as file:
        json.dump(entries, file, indent=4)

diary = load_diary()

while True:
    print("\n1. Yangi yozuv")
    print("2. Yozuvlarni ko'rish")
    print("3. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        note = input("Bugungi yozuv: ")
        diary.append(note)
        save_diary(diary)
        print("Yozuv saqlandi!")

    elif choice == "2":
        for i, note in enumerate(diary, 1):
            print(f"{i}. {note}")

    elif choice == "3":
        break
