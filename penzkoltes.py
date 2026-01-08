Lkoltesek = ["1200", "1500", "0", "900", "1400", "3150", "0"]

koltesek = []
for k in Lkoltesek:
    koltesek.append(int(k))

napok = ["Hétfő", "Kedd", "Szerda", "Csütörtök", "Péntek", "Szombat", "Vasárnap"]

atlag = round(sum(koltesek) / len(koltesek))
print("Napi átlagos költés:", atlag, "Ft")

db = 0
for k in koltesek:
    if k > 2000:
        db += 1
print("2000 Ft feletti költések száma:", db)

max_koltes = max(koltesek)
nap_index = koltesek.index(max_koltes)
print("Legtöbbet költötte:", napok[nap_index])

zsebpenz = int(input("Add meg a kapott zsebpénzt (Ft): "))
maradek = zsebpenz - sum(koltesek)

if maradek > 0:
    print("Maradt pénz a következő hétre:", maradek, "Ft")
else:
    print("Nem maradt pénz, hiány:", abs(maradek), "Ft")
