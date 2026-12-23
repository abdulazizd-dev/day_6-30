import string

password = input("Parolni kiriting: ")

score = 0

if len(password) >= 8:
    score += 1
if any(c.isupper() for c in password):
    score += 1
if any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(c in string.punctuation for c in password):
    score += 1

if score <= 2:
    print("Kuchsiz parol!")
elif score <= 4:
    print("O'rtacha parol!")
else:
    print("Kuchli parol!")

print("Ball:", score, "/ 5")
