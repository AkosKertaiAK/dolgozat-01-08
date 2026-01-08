import random

homersekletek = []

for i in range(12):
    homersekletek.append(random.randint(-20, 40))

honapok = ["Január", "Február", "Március", "Április","Május",
            "Június", "Július", "Augusztus","Szeptember", "Október",
            "November", "December"]

print("Havi átlaghőmérsékletek:")
for i in range(12):
    print(honapok[i], ":", homersekletek[i], "°C")

fagyos = 0
for h in homersekletek:
    if h < 0:
        fagyos += 1
print("Fagyos hónapok száma:", fagyos)

atlag = round(sum(homersekletek) / len(homersekletek))
print("Éves átlaghőmérséklet:", atlag, "°C")

max_h = max(homersekletek)
min_h = min(homersekletek)

print("Legmelegebb hónap:", honapok[homersekletek.index(max_h)], max_h, "°C")
print("Leghidegebb hónap:", honapok[homersekletek.index(min_h)], min_h, "°C")

for i, h in enumerate(homersekletek):
    if h > 30:
        print(f"Hőség volt {honapok[i]} hónapban! ({h} °C)")