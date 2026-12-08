
def elabora_regioni (path_file_regioni):
    
    mappa_regioni_dentro = {}
    
    with open(path_file_regioni, "r", encoding="utf-8") as f:
        righe = f.readlines()
        for riga in righe:
            riga = riga.rstrip()
            campi = riga.split(",")
            nome_regione = campi[0]
            indicatore_regionale = campi[1]
            mappa_regioni_dentro[nome_regione] = float(indicatore_regionale)
    return mappa_regioni_dentro

# DA RIVEDERE DA QUA IN POI

def elabora_province(path_file_province):
    # dati_province = []
    dati_province = dict()
    with open(path_file_province, "r", encoding="utf-8") as f:
        righe = f.readlines()
        for riga in righe:
            record_provincia = dict() # due modi per creare dizionario
            riga = riga.strip()
            campi = riga.split(".")
            # record_provincia = {
            #    "Regione":
            #    "Provincia"
            #    "Indicatore regionale":
            #  }
            record_provincia = {
                "Regione": campi[0],
                "Provincia": campi[1],
                "Indicatore regionale": float (campi [2])
            }
            dati_province.append(record_provincia)
        return dati_province

def confronto_indicatori (provincia, mappa_regioni, dati_province):

    record_provincia = dati_province[provincia]
    regione = record_provincia["Regione"]
    i_regionale = mappa_regioni[regione]
    i_provinciale = record_provincia["Indicatore provinciale"]
    
    # i provinciale › i regionale -------> dolciumi altrimenti carbone
    if i_provinciale > i_regionale:
        return "dolci"
    else:
        return "carbone"

    for record in dati_province:
        if record["Provincia"] == provincia:
            regione = record["Regione"]
            i_regionale = mappa_regioni[regione]

dati_province = elabora_province("province.csv")
mappa_regioni = elabora_regioni("regioni.csv")

print(dati_province)