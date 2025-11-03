liczba = input("Podaj wynik egzaminu (od zero do 100): ")

if int(liczba) in range(90, 100):
        print(f"Wynik {liczba} oznacza ocenę 5 :)")

elif int(liczba) in range(80, 89):
        print(f"Wynik {liczba} oznacza ocenę 4 :)")

elif int(liczba) in range(70, 79):
        print(f"Wynik {liczba} oznacza ocenę 3 :)")

elif int(liczba) in range(60, 69):
        print(f"Wynik {liczba} oznacza ocenę 2 :)")

elif int(liczba) in range(0, 59):
        print(f"Wynik {liczba} oznacza ocenę 1 :)")
