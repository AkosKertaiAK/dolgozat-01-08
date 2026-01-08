Ljegyek = [2, 2, 4, 5, 5, 3]

atlag = sum(Ljegyek) / len(Ljegyek)
print("Átlag:", atlag)

if atlag % 1 == 0.5:
    javit = input("Szeretnél javítani? i/n: ")

    if javit == "i":
        javitott = int(input("Add meg a javított jegyet: "))

        if javitott > atlag:
            felevi = int(atlag) + 1
        else:
            felevi = int(atlag)
    else:
        felevi = int(atlag)
else:
    felevi = round(atlag)

print("Félévi jegy:", felevi)
