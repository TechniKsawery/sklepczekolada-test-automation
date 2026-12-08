# Testy automatyczne sklepczekolada.pl

## PL

### O projekcie

Projekt zawiera 12 testów end-to-end (E2E) sklepu internetowego [sklepczekolada.pl](https://sklepczekolada.pl), napisanych w Pythonie z użyciem pytest i Playwright. Testy automatyzują kluczowe ścieżki użytkownika: przeglądanie i wyszukiwanie produktów, filtrowanie, koszyk, logowanie i rejestrację oraz kolejne etapy składania zamówienia. Testy działają na żywej stronie, więc ich wyniki mogą zależeć od dostępności sklepu i zmian w jego interfejsie.

### Wymagania

- Python 3.10 lub nowszy
- pip

### Instalacja

```bash
# Sklonuj repozytorium i przejdź do katalogu projektu
git clone https://github.com/TechniKsawery/sklepczekolada-test-automation.git
cd sklepczekolada-test-automation

# Utwórz środowisko wirtualne
python -m venv .venv
```

Aktywuj środowisko:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows cmd
.\.venv\Scripts\activate.bat
```

Następnie zainstaluj zależności i przeglądarkę Chromium:

```bash
python -m pip install -r requirements.txt
playwright install chromium
```

### Konfiguracja

Test logowania korzysta ze zmiennych `SHOP_EMAIL` i `SHOP_PASSWORD`. Możesz ustawić je w środowisku albo utworzyć w katalogu głównym plik `.env`:

```dotenv
SHOP_EMAIL=twoj-adres@example.com
SHOP_PASSWORD=twoje-haslo
SHOP_ALLOW_ORDER=0
```

Plik `.env` jest ignorowany przez Git — nie dodawaj do repozytorium prawdziwych danych logowania. Bez podanych danych logowania test używa wartości przykładowych, które nie muszą pozwolić na zalogowanie.

**Uwaga:** test składania zamówienia może złożyć prawdziwe zamówienie. W kodzie domyślna wartość `SHOP_ALLOW_ORDER` to `1`; ustaw `SHOP_ALLOW_ORDER=0`, aby pominąć wykonanie prawdziwego zamówienia. Uruchamiaj test zamówienia z wartością `1` tylko wtedy, gdy świadomie chcesz wykonać tę operację.

### Uruchamianie testów

Po aktywowaniu środowiska wirtualnego uruchom wszystkie testy:

```bash
python -m pytest tests/ -v
```

Domyślnie testy działają w trybie bez widocznego okna przeglądarki. Uruchom je z widocznym Chromium i spowolnieniem interakcji:

```bash
python -m pytest tests/ -v --headed --slowmo 500
```

Chromium jest już skonfigurowane w `pytest.ini` — nie dodawaj `--browser chromium` ponownie, bo przeglądarki z konfiguracji i wiersza poleceń mogą zostać uruchomione jako osobne warianty testów.

Aby uruchomić pojedynczy test:

```bash
python -m pytest "tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej" -v --headed
```

Lista testów obejmuje:

| ID | Scenariusz |
|---|---|
| TC_HOME_LOAD_001 | Załadowanie strony głównej |
| TC_NAV_CATEGORY_SELECT_002 | Przejście do kategorii czekolad w pastylkach |
| TC_FILTER_WEIGHT_APPLY_003 | Filtrowanie produktów według wagi |
| TC_SEARCH_KEYWORD_USE_004 | Wyszukiwanie produktu |
| TC_CART_ADD_PRODUCT_005 | Dodanie produktu do koszyka |
| TC_CART_FREE_SHIPPING_THRESHOLD_006 | Weryfikacja progu darmowej dostawy |
| TC_AUTH_LOGIN_VALID_007 | Logowanie do istniejącego konta |
| TC_AUTH_REGISTER_NEW_008 | Rejestracja nowego konta |
| TC_CHECKOUT_DELIVERY_LOCKER_009 | Wybór dostawy do paczkomatu |
| TC_CHECKOUT_GUEST_FORM_010 | Wypełnienie formularza zamówienia jako gość |
| TC_CHECKOUT_INVOICE_B2B_011 | Podanie danych do faktury VAT |
| TC_ORDER_SUBMIT_PAYMENT_012 | Złożenie zamówienia i przekierowanie do płatności |

### Struktura projektu

```text
sklepczekolada-test-automation/
├── .gitignore
├── pytest.ini
├── README.md
├── requirements.txt
├── TestCase_SklepCzekolada_realne.txt
└── tests/
    └── test_sklepczekolada.py
```

## EN

### About the project

This repository contains 12 end-to-end (E2E) tests for the [sklepczekolada.pl](https://sklepczekolada.pl) online store, written in Python with pytest and Playwright. The tests automate key user journeys, including browsing and searching for products, filtering, using the cart, logging in and registering, and proceeding through checkout. They run against the live website, so results may depend on the store's availability and changes to its interface.

### Requirements

- Python 3.10 or later
- pip

### Installation

```bash
# Clone the repository and enter the project directory
git clone https://github.com/TechniKsawery/sklepczekolada-test-automation.git
cd sklepczekolada-test-automation

# Create a virtual environment
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows cmd
.\.venv\Scripts\activate.bat
```

Then install the dependencies and Chromium:

```bash
python -m pip install -r requirements.txt
playwright install chromium
```

### Configuration

The login test uses the `SHOP_EMAIL` and `SHOP_PASSWORD` environment variables. Set them in your environment or create a `.env` file in the project root:

```dotenv
SHOP_EMAIL=your-email@example.com
SHOP_PASSWORD=your-password
SHOP_ALLOW_ORDER=0
```

The `.env` file is ignored by Git; do not commit real credentials. If no login credentials are provided, the test uses example values that may not allow a successful login.

**Warning:** the order-submission test can place a real order. The code defaults `SHOP_ALLOW_ORDER` to `1`; set `SHOP_ALLOW_ORDER=0` to skip placing a real order. Run the order test with the value set to `1` only if you deliberately intend to perform that action.

### Running the tests

After activating the virtual environment, run the full suite:

```bash
python -m pytest tests/ -v
```

Tests run without a visible browser window by default. To show Chromium and slow down interactions:

```bash
python -m pytest tests/ -v --headed --slowmo 500
```

Chromium is already configured in `pytest.ini`. Do not add `--browser chromium` again, as browser values from the configuration and command line may be treated as separate test runs.

To run a single test:

```bash
python -m pytest "tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej" -v --headed
```

The test suite covers:

| ID | Scenario |
|---|---|
| TC_HOME_LOAD_001 | Load the home page |
| TC_NAV_CATEGORY_SELECT_002 | Open the chocolate drops category |
| TC_FILTER_WEIGHT_APPLY_003 | Filter products by weight |
| TC_SEARCH_KEYWORD_USE_004 | Search for a product |
| TC_CART_ADD_PRODUCT_005 | Add a product to the cart |
| TC_CART_FREE_SHIPPING_THRESHOLD_006 | Verify the free-shipping threshold |
| TC_AUTH_LOGIN_VALID_007 | Log in to an existing account |
| TC_AUTH_REGISTER_NEW_008 | Register a new account |
| TC_CHECKOUT_DELIVERY_LOCKER_009 | Select parcel-locker delivery |
| TC_CHECKOUT_GUEST_FORM_010 | Fill in checkout details as a guest |
| TC_CHECKOUT_INVOICE_B2B_011 | Enter VAT invoice details |
| TC_ORDER_SUBMIT_PAYMENT_012 | Submit an order and verify the payment redirect |

### Project structure

```text
sklepczekolada-test-automation/
├── .gitignore
├── pytest.ini
├── README.md
├── requirements.txt
├── TestCase_SklepCzekolada_realne.txt
└── tests/
    └── test_sklepczekolada.py
```
