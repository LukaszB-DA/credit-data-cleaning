# Czyszczenie danych kredytowych — Excel/Power Query + Python

🇵🇱 Wersja polska · 🇬🇧 [English version](README.md)

## Opis

Ćwiczenie polegające na wyczyszczeniu tego samego, celowo "zabrudzonego" zbioru
danych bankowych (bazującego na prawdziwym historycznym zbiorze kredytowym
HMEQ, ~900 rekordów) dwoma niezależnymi metodami: Power Query oraz Python
(pandas). Był to mój pierwszy większy kontakt z Power Query na zbiorze tej
skali — kod/zapytania nie są dopracowane pod kątem elegancji, ale proces
czyszczenia jest kompletny i poprawny.

Warstwa błędów (formaty dat, duplikaty, niespójne zapisy braków danych itd.)
została celowo dodana do oryginalnych danych na potrzeby tego ćwiczenia —
nie jest to naturalny stan zbioru źródłowego.

## Problemy do wykrycia i naprawienia

- duplikaty (dokładne i "prawie identyczne" z drobnymi różnicami)
- daty w pięciu różnych formatach w jednej kolumnie
- niespójny separator dziesiętny i różne zapisy braków danych (`NULL`, `-`,
  `brak danych`, `N/A`, `?`, puste pole)
- niespójna wielkość liter i białe znaki w kolumnach kategorycznych
- nielogiczne wartości odstające (np. 99 lat stażu pracy, wskaźnik
  zadłużenia 999%, ujemna liczba linii kredytowych)

## Pliki

| Plik | Opis |
|---|---|
| `kredyty_dane_brudne.xlsx` | surowy plik wejściowy |
| `clean_credit_data_PQ.xlsx` | wynik czyszczenia w Power Query |
| `clean_credit_data.py` | skrypt czyszczący w Python/pandas |
| `kredyty_dane_czyste_python.xlsx` | wynik czyszczenia w Pythonie |

## Wynik

Obie niezależne ścieżki (Power Query i pandas) doprowadziły do identycznego
rezultatu końcowego: **674 wiersze, 0 duplikatów**, wszystkie kolumny w
poprawnych typach danych — co potwierdza spójność obu podejść.

## Wnioski

Największą wartością tego ćwiczenia nie było samo czyszczenie, tylko
zrozumienie *dlaczego* pewne błędy są groźniejsze niż inne — np. błędny
format daty w stylu `02/23/2025` potrafi się cicho, bez żadnego błędu,
przekonwertować na złą datę zamiast rzucić widoczny wyjątek. Python pozwala
też zastosować jedną regułę czyszczenia do wielu kolumn naraz, podczas gdy
Power Query w wersji "klikanej" wymaga tego osobno dla każdej kolumny.

---

*Autor: [LukaszB-DA](https://github.com/LukaszB-DA) · Projekt portfolio — czyszczenie danych kredytowych (Excel/Power Query + Python).*
