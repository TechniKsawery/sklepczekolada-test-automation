# Testy automatyczne - sklepczekolada.pl

## Wymagania
- Python 3.10+
- pip

## Instalacja

```bash
# 1. Sklonuj repozytorium
git clone https://github.com/TechniKsawery/Test-Case-y-SklepCzekolada.git
cd Test-Case-y-SklepCzekolada

# 2. Utwórz i aktywuj wirtualne środowisko
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
.\.venv\Scripts\activate  # Windows

# 3. Zainstaluj zależności
pip install pytest pytest-playwright pytest-base-url

# 4. Zainstaluj przeglądarkę Chromium
playwright install chromium
```

## Uruchamianie testów

### ✅ Zalecana komenda — 12 testów z widocznym oknem przeglądarki

```bash
.venv\Scripts\python.exe -m pytest tests/ -v --headed --slowmo 500
```

> Przeglądarka Chromium jest już ustawiona w `pytest.ini`, więc nie trzeba jej podawać w komendzie.
> Podanie `--browser chromium` **drugi raz** w komendzie uruchomiłoby każdy test dwukrotnie (24 zamiast 12).

### Inne przydatne komendy

```bash
# Wszystkie testy bez okna przeglądarki (szybciej)
.venv\Scripts\python.exe -m pytest tests/ -v

# Pojedynczy test z oknem
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --headed
```

## Struktura projektu

```text
Test-Case-y-SklepCzekolada/
├── .env                 # (ignorowany przez git) Hasła i loginy środowiskowe (SHOP_PASSWORD, SHOP_EMAIL)
├── pytest.ini           # Konfiguracja środowiska uruchomieniowego i flagi pytest
├── README.md            # Dokumentacja i instrukcja obsługi repozytorium (ten dokument)
├── requirements.txt     # Plik do szybkiej instalacji wymaganych modułów Pythona do testów
├── TestCase_SklepCzekolada_realne.txt # Lista założeń i kroków test-case'ów dla wszystkich scenariuszy
└── tests/
    └── test_sklepczekolada.py # Kod właściwy operacji i scenariuszy E2E
```
