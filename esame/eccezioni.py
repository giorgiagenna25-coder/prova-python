# with open("nazioni_3.txt", encoding = "utf-8") as f:
#    print(f.readline())

# nazioni_3.txt non esiste, quindi il codice genererà un'eccezione
# FileNotFoundError.

try:            # prova il blocco indentato
    with open("nazioni.txt", encoding = "utf-8") as f:
        print(f.readline())
    n = int(input("Inserisci un numero: "))
except FileNotFoundError as error:      # a meno che non esca questo tipo di errore
    print("Il file non è stato trovato")