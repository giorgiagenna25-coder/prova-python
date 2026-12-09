# si può aprire un file anche usando il metodo with (metodo alternativo)
# non necessita di specificare se il file deve essere in modalità lettura ("r") o scrittura ("w")
# il vantaggio è il fatto che non serve chiudere il file, perché apriamo il file con il with, ci
# lavoriamo sopra, ma appena usciamo dall'indentatura del with esso lo chiude automaticamente

import csv

with open("film.csv", encoding = "utf-8") as f:
    for line in f:
        print(line.rstrip().split(","))

print()
print("Differenza con le funzioni csv")
print()

with open("film.csv", encoding = "utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

print()

# Ma se volessimo banalmente fare la media dell'anno in cui sono usciti i vari film, avremmo bisogno
# di saltare la prima riga, che contiene sempre l'intestazione, e poi leggere la seconda colonna
# (indice 1) di ogni riga, convertire il valore in intero e calcolare la media

with open("film.csv", encoding = "utf-8") as f:
    f.readline()  # Salta l'intestazione --> la prima riga
    reader = csv.reader(f)      # Da qui il codice lavora solo con le righe del file csv dalla
                                # seconda in poi
    for row in reader:
        print(row)

# ogni with apre solo un file, quindi se vogliamo aprire più file dobbiamo usare più with, uno per
# ogni file
# se però dovessimo avere bisogno di due file in contemporanea conviene salvare le informazioni del 
# primo file, uscire dall'annidamento del primo with e aprire succesivamente un secondo with per il 
# secondo file, senza annidare i due with