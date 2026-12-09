jmeno = input("Zadej své jméno: ")
print("Vítej, " + jmeno + "!")

otazky = [
    {
        "otazka": "Co znamená zkratka CPU?",
        "moznosti": {
            "a": "Centrální procesorová jednotka",
            "b": "Paměť počítače",
            "c": "Program pro internet",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jak se nazývá základní jednotka informace?",
        "moznosti": {
            "a": "Metr",
            "b": "Bit",
            "c": "Liter",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "Který program slouží k psaní textu?",
        "moznosti": {
            "a": "Textový editor",
            "b": "Kalkulačka",
            "c": "Antivirový program",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Kolik hráčů jednoho týmu hraje na hřišti během fotbalového zápasu?",
        "moznosti": {
            "a": "8",
            "b": "11",
            "c": "22",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "Kolik metrů měří délka fotbalového hřiště, na kterém hrají profesionální hráči?",
        "moznosti": {
            "a": "75 m",
            "b": "120 m",
            "c": "100 m",
        },
        "spravna_odpoved": "c",
    },
]

skore = 0
maximalni_skore = len(otazky)

# Výpis a vyhodnocení všech otázek
for polozka in otazky:
    print(polozka["otazka"])
    print("a) " + polozka["moznosti"]["a"])
    print("b) " + polozka["moznosti"]["b"])
    print("c) " + polozka["moznosti"]["c"])

    odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ").lower()

    if odpoved == polozka["spravna_odpoved"]:
        print("Správně!")
        skore = skore + 1
    else:
        print("Špatně!")

    print("Tvoje skóre: " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")
    print()

print("Získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")

if skore == maximalni_skore:
    print("Vyborně")
elif skore >= maximalni_skore / 2:
    print("Dobra prace")
else:
    print("Zkus to znova")
