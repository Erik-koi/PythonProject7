airports = {}

while True:
    choice = input().lower()

    if choice == "uusi":
        icao = input()
        name = input()
        airports[icao] = name

    elif choice == "hae":
        icao = input()
        if icao in airports:
            print(airports[icao])
        else:
            print("Lentokenttää ei löydy")

    elif choice == "lopeta":
        break
