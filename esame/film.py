#si può aprire un file anche usando il metodo with (metodo alternativo)
#non necessita di specificare se il file deve essere in modalità lettura ("r") o scrittura ("w")
#il vantaggio è il fatto che non serve chiudere il file, perché apriamo il file con il with, ci
#lavoriamo sopra, ma appena usciamo dall'indentatura del with esso lo chiude automaticamente

with open("film.csv", encoding = "utf-8") as f: