lista = ["tél", "Tavasz", "nyár", "ősz", "Tanulás", "iskola"]
uj_lista = []

for szo in lista:
    if szo.startswith("t") or szo.startswith("T"):
        uj_lista.append(szo)

print("Új lista tartalma:")
for s in uj_lista:
    print(s)
