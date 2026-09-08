# Testy automatyczne - sklepczekolada.pl

## PL

### Wymagania
- Python 3.10+
- pip

### Instalacja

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

### Uruchamianie testów

#### Zalecana komenda — 12 testów z widocznym oknem przeglądarki

```bash
.venv\Scripts\python.exe -m pytest tests/ -v --headed --slowmo 500
```

> Przeglądarka Chromium jest już ustawiona w `pytest.ini`, więc nie trzeba jej podawać w komendzie.
> Podanie `--browser chromium` drugi raz uruchomiłoby każdy test dwukrotnie (24 zamiast 12).

#### Inne przydatne komendy

```bash
# Wszystkie testy bez okna przeglądarki (szybciej)
.venv\Scripts\python.exe -m pytest tests/ -v

# Pojedynczy test z oknem
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --headed
```

#### Komendy: pojedynczy test (gotowe do skopiowania)

```bash
# TC_HOME_LOAD_001
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --headed --slowmo 500

# TC_NAV_CATEGORY_SELECT_002
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_NAV_CATEGORY_SELECT_002_przejscie_do_kategorii_czekolady_w_pastylkach -v --headed --slowmo 500

# TC_FILTER_WEIGHT_APPLY_003
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_FILTER_WEIGHT_APPLY_003_filtrowanie_produktow_po_wadze_2_5_kg -v --headed --slowmo 500

# TC_SEARCH_KEYWORD_USE_004
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_SEARCH_KEYWORD_USE_004_wyszukiwanie_produktu_callebaut_811 -v --headed --slowmo 500

# TC_CART_ADD_PRODUCT_005
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CART_ADD_PRODUCT_005_dodanie_produktu_do_koszyka -v --headed --slowmo 500

# TC_CART_FREE_SHIPPING_THRESHOLD_006
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CART_FREE_SHIPPING_THRESHOLD_006_weryfikacja_darmowej_dostawy_powyzej_399_zl -v --headed --slowmo 500

# TC_AUTH_LOGIN_VALID_007
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_AUTH_LOGIN_VALID_007_logowanie_do_istniejacego_konta -v --headed --slowmo 500

# TC_AUTH_REGISTER_NEW_008
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_AUTH_REGISTER_NEW_008_rejestracja_nowego_konta_uzytkownika -v --headed --slowmo 500

# TC_CHECKOUT_DELIVERY_LOCKER_009
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_DELIVERY_LOCKER_009_wybor_dostawy_paczkomat -v --headed --slowmo 500

# TC_CHECKOUT_GUEST_FORM_010
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_GUEST_FORM_010_wypelnienie_formularza_jako_gosc -v --headed --slowmo 500

# TC_CHECKOUT_INVOICE_B2B_011
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_INVOICE_B2B_011_dodanie_danych_do_faktury_vat -v --headed --slowmo 500

# TC_ORDER_SUBMIT_PAYMENT_012
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci -v --headed --slowmo 500
```

### Struktura projektu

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

---

## EN

### Requirements
- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/TechniKsawery/Test-Case-y-SklepCzekolada.git
cd Test-Case-y-SklepCzekolada

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
.\.venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install pytest pytest-playwright pytest-base-url

# 4. Install the Chromium browser
playwright install chromium
```

### Running tests

#### Recommended command — 12 tests with a visible browser window

```bash
.venv\Scripts\python.exe -m pytest tests/ -v --headed --slowmo 500
```

> Chromium is already configured in `pytest.ini`, so it does not need to be added in the command.
> Adding `--browser chromium` again would run each test twice (24 instead of 12).

#### Other useful commands

```bash
# All tests without browser window (faster)
.venv\Scripts\python.exe -m pytest tests/ -v

# Single test with browser window
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --headed
```

#### Single test commands (ready to copy)

```bash
# TC_HOME_LOAD_001
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej -v --headed --slowmo 500

# TC_NAV_CATEGORY_SELECT_002
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_NAV_CATEGORY_SELECT_002_przejscie_do_kategorii_czekolady_w_pastylkach -v --headed --slowmo 500

# TC_FILTER_WEIGHT_APPLY_003
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_FILTER_WEIGHT_APPLY_003_filtrowanie_produktow_po_wadze_2_5_kg -v --headed --slowmo 500

# TC_SEARCH_KEYWORD_USE_004
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_SEARCH_KEYWORD_USE_004_wyszukiwanie_produktu_callebaut_811 -v --headed --slowmo 500

# TC_CART_ADD_PRODUCT_005
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CART_ADD_PRODUCT_005_dodanie_produktu_do_koszyka -v --headed --slowmo 500

# TC_CART_FREE_SHIPPING_THRESHOLD_006
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CART_FREE_SHIPPING_THRESHOLD_006_weryfikacja_darmowej_dostawy_powyzej_399_zl -v --headed --slowmo 500

# TC_AUTH_LOGIN_VALID_007
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_AUTH_LOGIN_VALID_007_logowanie_do_istniejacego_konta -v --headed --slowmo 500

# TC_AUTH_REGISTER_NEW_008
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_AUTH_REGISTER_NEW_008_rejestracja_nowego_konta_uzytkownika -v --headed --slowmo 500

# TC_CHECKOUT_DELIVERY_LOCKER_009
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_DELIVERY_LOCKER_009_wybor_dostawy_paczkomat -v --headed --slowmo 500

# TC_CHECKOUT_GUEST_FORM_010
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_GUEST_FORM_010_wypelnienie_formularza_jako_gosc -v --headed --slowmo 500

# TC_CHECKOUT_INVOICE_B2B_011
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_CHECKOUT_INVOICE_B2B_011_dodanie_danych_do_faktury_vat -v --headed --slowmo 500

# TC_ORDER_SUBMIT_PAYMENT_012
.venv\Scripts\python.exe -m pytest tests/test_sklepczekolada.py::test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci -v --headed --slowmo 500
```

### Project structure

```text
Test-Case-y-SklepCzekolada/
├── .env                 # (ignored by git) Environment passwords and logins (SHOP_PASSWORD, SHOP_EMAIL)
├── pytest.ini           # Runtime configuration and pytest flags
├── README.md            # Repository documentation and instructions (this file)
├── requirements.txt     # Quick install file for required Python testing packages
├── TestCase_SklepCzekolada_realne.txt # List of assumptions and steps for all test case scenarios
└── tests/
    └── test_sklepczekolada.py # Main E2E test scenarios and logic
```
