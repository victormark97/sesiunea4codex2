

# range(10) -> [0, 1, 2, 3, 4, 5, .. 9]

# range(5, 10) -> [5, 6, 7, 8, 9]

# range(0, 10, 2) -> [0, 2, 4, 6, 8]

BASE_URL = "api.spotify.com"

def adunare_cu_10(numar1, numar2=10):
    print(f"Se aduna {numar1} cu {numar2}")
    suma = numar1 + numar2
    print(BASE_URL)
    return suma


text = "Aceasta propozitie are 4 e-uri"

numarator = 0

for litera in text:
    if litera == "e":
        numarator += 1

mesaj = f"Sunt {numarator} e-uri"

print(mesaj)


print(adunare_cu_10(55, 100))


print("gata")