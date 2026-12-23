class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(f"+{amount}")
            print("Pul muvaffaqiyatli qo'shildi!")
        else:
            print("Noto'g'ri summa!")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.history.append(f"-{amount}")
            print("Pul yechildi!")
        else:
            print("Mablag' yetarli emas!")

    def show_balance(self):
        print(f"Hisob egasi: {self.owner}")
        print(f"Balans: ${self.balance}")

    def show_history(self):
        print("Operatsiyalar tarixi:")
        for item in self.history:
            print(item)

account = BankAccount("Abdulaziz", 1000)

while True:
    print("\n1. Balans")
    print("2. Pul qo'shish")
    print("3. Pul yechish")
    print("4. Tarix")
    print("5. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        account.show_balance()

    elif choice == "2":
        amount = float(input("Summa: "))
        account.deposit(amount)

    elif choice == "3":
        amount = float(input("Summa: "))
        account.withdraw(amount)

    elif choice == "4":
        account.show_history()

    elif choice == "5":
        break
