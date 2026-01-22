# Zadanie: Suma liczb parzystych od 1 do 100

suma = 0

# range(1, 101) generuje liczby od 1 do 100
for liczba in range(1, 101):
    # Operator % (modulo) sprawdza resztę z dzielenia
    # Jeśli liczba % 2 == 0, to liczba jest parzysta
    if liczba % 2 == 0:
        suma = suma + liczba

print(f"Suma wszystkich liczb parzystych od 1 do 100 wynosi: {suma}")