inventory = {}

while True:
    print("\n1. Mahsulot qo'shish")
    print("2. Mahsulotlarni ko'rish")
    print("3. Mahsulot sotish")
    print("4. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        name = input("Mahsulot nomi: ")
        quantity = int(input("Miqdori: "))

        inventory[name] = inventory.get(name, 0) + quantity
        print("Mahsulot qo'shildi!")

    elif choice == "2":
        for name, quantity in inventory.items():
            print(name, "-", quantity, "dona")

    elif choice == "3":
        name = input("Mahsulot nomi: ")
        quantity = int(input("Sotiladigan miqdor: "))

        if inventory.get(name, 0) >= quantity and quantity > 0:
            inventory[name] -= quantity
            print("Sotuv amalga oshirildi!")
        else:
            print("Mahsulot yetarli emas!")

    elif choice == "4":
        break
