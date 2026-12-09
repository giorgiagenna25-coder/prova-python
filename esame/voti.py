NOMEFILE = "voti.csv"

f = open(NOMEFILE, "r", encoding = "utf-8")     #oggetto generico di apertura file

voti = []
"""
# così creiamo una tabella con tutto il contenuto del csv
for riga in f:
    campi = riga.rstrip().split(",")        #rstrip() toglie tutti gli '\n'
                                            #split(",") divide dove c'è una virgola e rstituisce una stringa
    campi[1] = int(campi[1])
    campi[2] = int(campi[2])
    voti.append(campi)

print(voti)
"""

#c'è un modo per usare direttamente le funzioni dei csv
import csv

reader = csv.reader(f)      #non molto diverso da f, ma ha già tutti i metodi per elaborare direttamente un csv
                            #è più veloce
                            #non servono tutti i passaggi di prima (rstrip e split)

for campi in reader:        #iteriamo direttamente sull'oggetto reader
    campi[1] = int(campi[1])
    campi[2] = int(campi[2])
    voti.append(campi)
    
print(voti)

f.close()