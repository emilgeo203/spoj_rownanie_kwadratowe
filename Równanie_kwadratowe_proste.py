//czytam dane dopoki sie nie skoncza
while True:
    try:
        linia = input()
    except EOFError: //koniec danych - wyjscie z petli
        break
    if linia.strip() == "":
        continue

   //wyciagam a,b,c
    liczby = linia.split()
    a = float(liczby[0])
    b = float(liczby[1])
    c = float(liczby[2])

# Liczę deltę i wypisuję liczbę rozwiązań
    delta = b * b - 4 * a * c
    if delta > 0:
        print(2)
    elif delta == 0:
        print(1)
    else:
        print(0)

