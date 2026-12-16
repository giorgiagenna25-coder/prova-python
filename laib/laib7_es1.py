# Dividere tutte le parole del file
# Contare quante volte una parola compare
with open("input_es7.txt", "r", encoding="utf-8") as f:
    conteggio = {}
    for riga in f:
        divise = riga.rstrip().split(" ")
        #print(divise)
        for parola in divise:
            if parola in conteggio:
                conteggio[parola] += 1
            else:
                conteggio[parola] = 1


for parola in sorted(conteggio):
    print(f"{parola}: {conteggio[parola]}")


# Stampare ogni parola con accanto quante volte è comparsa

# Visualizzare le 5 parole più frequenti