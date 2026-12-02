
#   Czytnik  - skąd brać dane (tu: klawiatura / standardowe wejście)
#   Licznik  - jak liczyć wynik (tu: delta)
#   Pisarz   - gdzie wypisać wynik (tu: ekran)
#   Serwis   - łączy klocki w całość, nie wiedząc, jak są zbudowane w środku
#   Aplikacja - składa konkretne klocki i uruchamia serwis

from typing import Protocol


# ---------- 1. PROTOKOŁY (umowy) ----------
# Protokół mówi tylko JAKIE metody musi mieć klocek, a nie JAK mają działać.


class CzytnikWspolczynnikow(Protocol):
    # Zwraca (a, b, c) albo None, gdy danych już nie ma
    def wczytaj(self) -> tuple[float, float, float] | None:
        ...


class LicznikRozwiazan(Protocol):
    def policz(self, a: float, b: float, c: float) -> int:
        ...


class PisarzWyniku(Protocol):
    def wypisz(self, wynik: int) -> None:
        ...


# ---------- 2. KONKRETNE KLOCKI ----------
# Każda klasa spełnia jeden z protokołów, bo ma metodę o tej samej nazwie.

class CzytnikZTerminala:
    # Zamienia linię tekstu na trzy liczby
    def _zamien_na_liczby(self, linia: str) -> tuple[float, float, float]:
        a, b, c = linia.split()
        return float(a), float(b), float(c)

    # Wczytuje kolejny zestaw danych
    def wczytaj(self) -> tuple[float, float, float] | None:
        while True:
            try:
                linia = input()
            except EOFError:  # koniec danych -> sygnalizujemy to przez None
                return None

            if linia.strip() == "":  # pusta linia -> próbujemy następną
                continue

            return self._zamien_na_liczby(linia)


class LicznikDelta:
    # Sama matematyka: nic nie wie o klawiaturze ani o ekranie
    def policz(self, a: float, b: float, c: float) -> int:
        delta = b * b - 4 * a * c
        if delta > 0:
            return 2
        elif delta == 0:
            return 1
        else:
            return 0


class PisarzNaEkran:
    def wypisz(self, wynik: int) -> None:
        print(wynik)


# ---------- 3. SERWIS (logika programu) ----------
# Serwis dostaje klocki z zewnątrz (wstrzykiwanie zależności).
# Zna tylko protokoły, więc działa z KAŻDYM czytnikiem, licznikiem i pisarzem.

class SerwisRownan:
    def __init__(
        self,
        czytnik: CzytnikWspolczynnikow,
        licznik: LicznikRozwiazan,
        pisarz: PisarzWyniku,
    ) -> None:
        self.czytnik = czytnik
        self.licznik = licznik
        self.pisarz = pisarz

    # Główna pętla: wczytaj -> policz -> wypisz, aż skończą się dane
    def uruchom(self) -> None:
        while True:
            dane = self.czytnik.wczytaj()
            if dane is None:
                break

            a, b, c = dane
            wynik = self.licznik.policz(a, b, c)
            self.pisarz.wypisz(wynik)


# ---------- 4. START PROGRAMU ----------
# Jedyne miejsce, gdzie wybieramy KONKRETNE klocki i je składamy.

def main() -> None:
    serwis = SerwisRownan(
        czytnik=CzytnikZTerminala(),
        licznik=LicznikDelta(),
        pisarz=PisarzNaEkran(),
    )
    serwis.uruchom()


# Uruchom main() tylko wtedy, gdy plik odpalamy bezpośrednio
# (a nie gdy ktoś go importuje do innego pliku)
if __name__ == "__main__":
    main()