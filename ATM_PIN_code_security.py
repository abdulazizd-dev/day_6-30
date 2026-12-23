correct_pin = "1234"
attempts = 3

while attempts > 0:
    pin = input("PIN kodni kiriting: ")

    if pin == correct_pin:
        print("Kirish muvaffaqiyatli!")
        break
    else:
        attempts -= 1
        print("PIN noto'g'ri!")
        print("Qolgan urinishlar:", attempts)

if attempts == 0:
    print("Hisob bloklandi!")
