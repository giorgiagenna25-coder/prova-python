
import csv

# Leggere e salvarele informazioni sugli avvistamenti

def leggi_storico(path_file_avvistamenti):

    with open(path_file_avvistamenti, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f, fieldnames=["data", "ora", "paese", "forma", "durata", "descrizione"])
        record_ufo = list(reader)
    return record_ufo

# Trovare il paese con più avvistamenti
def paese_piu_visitato(record_ufo):
    visite_paesi = {}
    for record in record_ufo:
        if record["paese"] in visite_paesi:
            visite_paesi[record["paese"]] += 1
        else:
            visite_paesi[record["paese"]] = 1

    paese_alieno = max(visite_paesi, key=visite_paesi.get)

    return paese_alieno


# Trovare l'avvistamento di maggiore durata
def avvistamento_piu_lungo(record_ufo):
    avvistamento = max(record_ufo, key=lambda r:int(r["durata"]))
    return avvistamento

record_ufo = leggi_storico("testi esame/avvistamenti ufo/ufo_sightings.csv")

print(f"Paese con il maggior numero di avvistamenti: {paese_piu_visitato(record_ufo)}")
avvistamento = avvistamento_piu_lungo(record_ufo)
