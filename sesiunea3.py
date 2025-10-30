

BASE_URL = "api.spotify.com"

def adunare_cu_10(numar1, numar2=10):
    print(f"Se adunasdasdasa {numar1} cu {numar2}")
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