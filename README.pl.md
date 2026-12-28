# Testy automatyczne sklepu sklepczekolada.pl

🇬🇧 [English](README.md) · 🇵🇱 Polski · 🇩🇪 [Deutsch](README.de.md)

12 testów end-to-end działającego sklepu [sklepczekolada.pl](https://sklepczekolada.pl), napisanych w Pythonie z użyciem pytest i Playwright. Przechodzą drogę klienta: przeglądanie, wyszukiwanie, koszyk, konto i zamówienie.

Testy działają na żywej stronie, więc ich wyniki mogą zależeć od dostępności sklepu i zmian w jego interfejsie.

## Scenariusze

| ID | Scenariusz |
|---|---|
| TC_HOME_LOAD_001 | Załadowanie strony głównej |
| TC_NAV_CATEGORY_SELECT_002 | Przejście do kategorii czekolad w pastylkach |
| TC_FILTER_WEIGHT_APPLY_003 | Filtrowanie produktów według wagi |
| TC_SEARCH_KEYWORD_USE_004 | Wyszukiwanie produktu |
| TC_CART_ADD_PRODUCT_005 | Dodanie produktu do koszyka |
| TC_CART_FREE_SHIPPING_THRESHOLD_006 | Sprawdzenie progu darmowej dostawy |
| TC_AUTH_LOGIN_VALID_007 | Logowanie do istniejącego konta |
| TC_AUTH_REGISTER_NEW_008 | Rejestracja nowego konta |
| TC_CHECKOUT_DELIVERY_LOCKER_009 | Wybór dostawy do paczkomatu |
| TC_CHECKOUT_GUEST_FORM_010 | Wypełnienie formularza zamówienia jako gość |
| TC_CHECKOUT_INVOICE_B2B_011 | Podanie danych do faktury VAT |
| TC_ORDER_SUBMIT_PAYMENT_012 | Złożenie zamówienia i przekierowanie do płatności |

Szczegółowe przypadki testowe: [`TestCase_SklepCzekolada_realne.txt`](TestCase_SklepCzekolada_realne.txt).

## Instalacja

Potrzebny jest Python 3.10 lub nowszy.

```bash
git clone https://github.com/TechniKsawery/sklepczekolada-test-automation.git
cd sklepczekolada-test-automation
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install chromium
```

## Konfiguracja

Testy czytają ustawienia ze zmiennych środowiskowych. Pliku `.env` nie wczytują.

```bash
# Linux / macOS
export SHOP_EMAIL="twoj-adres@example.com"
export SHOP_PASSWORD="twoje-haslo"
```

```powershell
# Windows PowerShell
$env:SHOP_EMAIL = "twoj-adres@example.com"
$env:SHOP_PASSWORD = "twoje-haslo"
```

Bez danych logowania test używa wartości przykładowych, które nie muszą zadziałać.

> ⚠️ **Domyślnie test 012 nie finalizuje zamówienia.** Wypełnia formularz i zatrzymuje się przed przyciskiem „Kupuję i płacę”.

Aby włączyć finalizację, ustaw `SHOP_ALLOW_ORDER=1`. Test złoży wtedy prawdziwe zamówienie w działającym sklepie, które może tam zostać jako nieopłacone, nawet jeśli nie zapłacisz.

```bash
# Linux / macOS
SHOP_ALLOW_ORDER=1 python -m pytest "tests/test_sklepczekolada.py::test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci"
```

```powershell
# Windows PowerShell
$env:SHOP_ALLOW_ORDER = "1"
python -m pytest "tests/test_sklepczekolada.py::test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci"
Remove-Item Env:SHOP_ALLOW_ORDER
```

Test 008 przy każdym uruchomieniu rejestruje w sklepie nowe konto.

## Uruchamianie

```bash
python -m pytest tests/ -v                          # wszystkie testy, bez okna przeglądarki
python -m pytest tests/ -v --headed --slowmo 500    # widoczna przeglądarka, wolniej
python -m pytest "tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej" -v
```

Chromium jest już ustawione w `pytest.ini`, więc nie dodawaj `--browser chromium`.

## Autor

Ksawery Bloch, [@TechniKsawery](https://github.com/TechniKsawery)
