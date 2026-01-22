def czy_pierwsza(n):
    # Liczby mniejsze niż 2 nie są pierwsze
    if n < 2:
        return False
    
    # Sprawdzamy czy n dzieli się przez jakąkolwiek liczbę od 2 do n-1
    for i in range(2, n):
        if n % i == 0:
            return False # Znalazł dzielnik, więc nie jest pierwsza
            
    return True # Nie znalazł żadnego dzielnika

print ("---TESTER LICZB PIERWSZYCH---")
print ("Wpisz 'koniec', aby wyjść z programu")
while True:
    wejscie = input("Podaj liczbę do sprawdzenia: (lub wpisz 'koniec') ").lower()
    #Sprawdzamy czy uzytkownic chce wyjsc
    if wejscie == 'koniec':
        print("Dziekuje za skorzystanie z programu. Do widzenia!")
        break #Przerywa petle i konczy program
    try: # Przykład użycia:
        liczba = int(wejscie)
        if czy_pierwsza(liczba):
            print(f"Liczba {liczba} jest pierwsza!")
        else:
            print(f"Liczba {liczba} nie jest pierwsza.")
    except ValueError:
        print("Blad podaj liczbe calkowita")