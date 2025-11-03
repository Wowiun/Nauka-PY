imie = input("jak masz na imie? ")
wiek = input("Ile masz lat? ")

print("Cześć " + imie +"! Masz " + wiek + " lat")

if int(wiek) >= 18:
    print("Jesteś pełnoletni")
else:
    print("Jestes niepelnoletni")