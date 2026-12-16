#sparse_array_sum(a, b)
def main():
    a = {5: 4, 9: 2, 10: 9}
    b = {5: 4, 8: 4, 10: 4}

    print("a è", a)
    print("b è", b)
    print("La somma di a e b è: ", sparse_array_sum(a, b))

def sparse_array_sum(a,b):
    risultato = dict(a)  #fa una copia di "a" per farla diventare il risultato
    for key in b:
        if key in risultato:
            risultato[key] = risultato[key] + b[key]
        else:
            risultato[key] = b[key]
    return risultato

main()