light = input("Jakie widzisz swiatlo? (zielone, zolte, czerwone)")

match light:
    case "zielone":
        print("mozesz jechac")
    case 'zolte':
        print("przygotuj sie")
    case 'czerwone':
        print("stop")
    case _:
        print("Nie znam tego koloru")