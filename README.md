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

```bash
# Wszystkie testy (w tle, bez okna)
pytest tests/ -v --browser chromium

# Pojedynczy plik
pytest tests/test_sklepczekolada.py -v --browser chromium

# Pojedynczy test
pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --browser chromium

# Z widoczną przeglądarką (headed mode) i delikatnym opóźnieniem
pytest tests/ -v --browser chromium --headed --slowmo 500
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
