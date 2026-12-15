file_1 = open("testi esame/collegamenti carichi/misure.txt", "r", encoding="utf-8")
file_2 = open("testi esame/collegamenti carichi/collegamenti.txt", "r", encoding="utf-8")

"""
capacita = [
	{ "nodo1": "N01" ,
	  "nono2": "N02" ,
	  "capacita": 100. },
	{ "nodo1": "N02" ,
	  "nodo2": "N03" ,
	  "capacita": 80 },
]


capacita = { 
	(“N01” , “N02”): 100,
	 (“N02” , “N03”): 80
 }
"""

def leggi_file(nome_file):
	lista = []
	with open(f"testi esame/collegamenti carichi/{nome_file}", "r", encoding="utf-8") as f:
		for line in f:		
			campi = line.rstrip("\n").split(";")
			lista.append (
				{ 
					"nodo1": campi[0],
					"nodo2": campi[1],
					"valore": int(campi[2])
 				}
			)
		return lista

# Leggo i due file dentro due liste di dizionari
capacita= leggi_file("collegamenti.txt")
carichi = leggi_file("misure.txt")

report = open("report.txt", "w", encoding = "utf-8")
report.write(f"Numero di collegamenti totale: {len(carichi)}")
print("     Misure lette:" , len(carichi), file =report)

#contare il numero totale di collegamenti e il numero totale di misure lette;
#calcolare, per ogni nodo, il carico totale associato, sommando tutti i carichi dei collegamenti in cui il nodo compare;

nodi = set()
for collegamento in capacita:
	nodi.add(collegamento["nodo1"])
	nodi.add(collegamento["nodo2"])

#print(nodi)

max_carico_tot = 0		#lo azzero prima di iniziare il ciclo perché considera tutti
for nodo in nodi:
	carico_tot = 0
	# calcolo il carico_tot in questo nodo
	for carico in carichi:
		if carico["nodo1"] == nodo or carico["nodo2"] == nodo:
			carico_tot += carico["valore"]
	
	#carico totale massimo
	if carico_tot > max_carico_tot:
		max_carico_tot = carico_tot
		nodo_max_carico_tot = nodo

	print(f"Carico totale del nodo {nodo} = {carico_tot}")

# individuare i collegamenti per cui il carico supera la capacità;

sovraccarichi = { nodo: 0 for nodo in nodi}
	#oppure lo scrivi così:
sovraccarichi = {}
for nodo in nodi:
	sovraccarichi[nodo] = 0
for capac in capacita:

	#cerca la capacità dello stesso nodo
	if capac["nodo1"] == ["nodo1"] and capac["nodo2"] == carico["nodo2"]:
		if capac["valore"] < capac["valore"]:
			print(capac["nodo1"], capac["nodo2"], "sovraccarico")
			sovraccarichi[capac["nodo1"]] += 1
			sovraccarichi[capac["nodo2"]] += 1

print(sovraccarichi)
	
# per ogni nodo, determinare quanti collegamenti sovraccarichi lo coinvolgono;
print("Collegamenti sovraccarichi:", file=report)
for nodo in nodi:
    print(f"   Nodo {nodo} = {sovraccarichi[nodo]}", file=report)

# individuare i nodi critici, ossia quelli coinvolti in 
# almeno due collegamenti sovraccarichi;

print("Collegamenti critici:", file=report)
for nodo in nodi:
    if sovraccarichi[nodo]>=2:
        print(f"Nodo {nodo} = {sovraccarichi[nodo]}", file=report)


# individuare il nodo con il carico totale massimo.
print(f"Carico totale massimo: nodo {nodo_max_carico_tot} = {max_carico_tot}", file=report)