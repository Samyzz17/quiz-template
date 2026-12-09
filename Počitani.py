kladna_cisla = 0

for _ in range(5):
    cislo = int(input("Zadej celé číslo: "))
    if cislo > 0:
        kladna_cisla += 1

print("Počet kladných čísel:", kladna_cisla)
