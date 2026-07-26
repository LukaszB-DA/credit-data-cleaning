import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime


def parse_date(text):
    """
    Parse a date string that may appear in one of several known formats.
    Parsuje tekst z datą, który może występować w jednym z kilku znanych formatów.
    """
    # empty value -> no date to parse / puste pole -> brak daty do sparsowania
    if pd.isna(text) or text == "":
        return pd.NaT  # NaT = "Not a Time", pandas' equivalent of NaN for dates / odpowiednik NaN dla dat

    # known formats present in the raw data, tried in order
    # znane formaty występujące w surowych danych, sprawdzane po kolei
    formats_to_try = [
        "%m/%d/%Y",   # 03/15/2023 (US style / styl amerykański)
        "%d.%m.%Y",   # 15.03.2023 (PL style / styl polski)
        "%Y-%m-%d",   # 2023-03-15 (ISO)
        "%d-%m-%y",   # 15-03-23
        "%d %B %Y",   # 16 August 2023 (text month / tekstowy miesiąc)
    ]

    for fmt in formats_to_try:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue  # this format didn't match, try the next one / ten format nie pasował, próbuj dalej

    # nothing matched, or the date is calendar-impossible (e.g. 31.02.2023)
    # nic nie pasowało, albo data jest fizycznie niemożliwa (np. 31.02.2023)
    return pd.NaT


# --- config / konfiguracja ---------------------------------------------------
# all the column groups and constants used below, kept together for readability
# wszystkie grupy kolumn i stałe użyte poniżej, zebrane razem dla czytelności

script_dir = Path(__file__).parent
input_path = script_dir / "kredyty_dane_brudne.xlsx"
output_path = script_dir / "kredyty_dane_czyste_python.xlsx"

# all the different ways "missing" shows up in the raw data
# wszystkie warianty zapisu braku danych występujące w surowych danych
missing_markers = ["-", "NULL", "null", "N/A", "brak danych", "?", "  ", ""]

numeric_cols = ["MORTDUE", "VALUE", "YOJ", "DEROG", "DELINQ", "CLAGE", "NINQ", "CLNO", "DEBTINC"]
text_cols = ["REASON", "JOB"]
int_cols = ["DEROG", "DELINQ", "NINQ", "CLNO"]  # counters -> whole numbers / liczniki -> liczby całkowite


# --- load raw data / wczytanie surowych danych -------------------------------
df = pd.read_excel(input_path, sheet_name="Dane_surowe")


# --- numeric columns: unify missing values, fix decimal separator, convert type
# --- kolumny liczbowe: ujednolicenie braków danych, poprawa separatora, zmiana typu

# replace every missing-value variant with a real NA, across all numeric columns at once
# zamiana każdego wariantu braku danych na prawdziwe NA, dla wszystkich kolumn liczbowych naraz
df[numeric_cols] = df[numeric_cols].replace(missing_markers, pd.NA)

# decimal comma -> dot (Python needs a dot regardless of locale)
# przecinek dziesiętny -> kropka (Python zawsze wymaga kropki, niezależnie od locale)
for col in numeric_cols:
    df[col] = df[col].str.replace(",", ".", regex=False)

# convert all numeric columns from text to actual numbers in one call
# konwersja wszystkich kolumn liczbowych z tekstu na faktyczne liczby jednym wywołaniem
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric)


# --- text columns: unify missing values, casing and stray characters --------
# --- kolumny tekstowe: ujednolicenie braków danych, wielkości liter i zbędnych znaków

df[text_cols] = df[text_cols].replace(missing_markers, pd.NA)

for col in text_cols:
    df[col] = df[col].str.strip()          # remove leading/trailing whitespace / usuń białe znaki z brzegów
    df[col] = df[col].str.rstrip(".")       # remove trailing dot, e.g. "HomeImp." / usuń kropkę na końcu
    df[col] = df[col].str.capitalize()      # normalize casing, e.g. "OTHER" -> "Other" / ujednolicenie wielkości liter

# capitalize() can't handle mid-word capitals, fix the known exceptions manually
# capitalize() nie radzi sobie z wielką literą w środku słowa, poprawiamy znane wyjątki ręcznie
df["JOB"] = df["JOB"].replace("Profexe", "ProfExe")
df["REASON"] = df["REASON"].replace("Homeimp", "HomeImp")
df["REASON"] = df["REASON"].replace("Debtcon", "DebtCon")


# --- outliers / wartości odstające -------------------------------------------
# np.nan is used here instead of pd.NA — pd.NA caused issues on these float64 columns
# np.nan użyte tutaj zamiast pd.NA — pd.NA powodowało problemy na tych kolumnach typu float64

df.loc[df["CLNO"] < 0, "CLNO"] = np.nan          # negative credit line count is impossible / ujemna liczba linii kredytowych jest niemożliwa
df.loc[df["YOJ"] > 60, "YOJ"] = np.nan           # 60+ years at one job is not realistic / 60+ lat na jednym stanowisku jest nierealne
df.loc[df["DEBTINC"] == 999, "DEBTINC"] = np.nan  # known injected outlier value / znana, celowo wstrzyknięta wartość odstająca


# --- dates / daty -------------------------------------------------------------
df["Data_Wniosku"] = df["Data_Wniosku"].apply(parse_date)


# --- duplicates / duplikaty ---------------------------------------------------
# compare on every column except ID and date, since those naturally differ
# even for what is otherwise the same underlying record
# porównanie po wszystkich kolumnach poza ID i datą, bo te naturalnie się różnią
# nawet dla tego samego, powtórzonego rekordu
business_cols = [col for col in df.columns if col not in ["ID_Klienta", "Data_Wniosku"]]
df = df.drop_duplicates(subset=business_cols)


# --- final type cleanup / ostatnia poprawka typów ----------------------------
# DEROG/DELINQ/NINQ/CLNO are counts, not continuous values -> nullable integer type
# DEROG/DELINQ/NINQ/CLNO to liczniki, nie wartości ciągłe -> typ całkowity z obsługą braków
df[int_cols] = df[int_cols].astype("Int64")


# --- save result / zapis wyniku -----------------------------------------------
df.to_excel(output_path, index=False, sheet_name="Dane_czyste")
print(f"Saved to / Zapisano do: {output_path}")
