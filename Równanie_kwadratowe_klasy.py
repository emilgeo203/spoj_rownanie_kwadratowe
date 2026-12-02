class Rownanie:
    def __init__(self, a:float, b:float, c:float):
        self.a = a
        self.b = b
        self.c = c

    #Liczę deltę

    def _delta(self) -> float:
        return self.b * self.b - 4 * self.a * self.c

    #Zwraca liczbę rozwiązań na podst Delty

    def liczba_rozwiazan(self) -> int:
        delta = self._delta()
        if delta > 0:
            return 2
        elif delta == 0:
            return 1
        else:
            return 0

# Czytamy dane, dopóki się nie skończą
while True:
    try:
        linia = input()
    except EOFError:  # koniec danych -> wychodzimy z pętli
        break

    # Pomijamy puste linie
    if linia.strip() == "":
        continue

    # Rozpakowanie: trzy kawałki listy trafiają od razu do a, b, c
    a, b, c = linia.split()

    # Tworzymy obiekt i pytamy go o wynik
    rownanie = Rownanie(float(a), float(b), float(c))
    print(rownanie.liczba_rozwiazan())