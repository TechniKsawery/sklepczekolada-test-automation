# E-Commerce-Testautomatisierung: sklepczekolada.pl

🇬🇧 [English](README.md) · 🇵🇱 [Polski](README.pl.md) · 🇩🇪 Deutsch

12 End-to-End-Tests des laufenden Onlineshops [sklepczekolada.pl](https://sklepczekolada.pl), geschrieben in Python mit pytest und Playwright. Sie folgen dem Weg eines Kunden: Stöbern, Suche, Warenkorb, Konto und Bestellung.

Die Tests laufen gegen den echten Shop. Die Ergebnisse können daher von dessen Verfügbarkeit und von Änderungen der Oberfläche abhängen.

## Szenarien

| ID | Szenario |
|---|---|
| TC_HOME_LOAD_001 | Laden der Startseite |
| TC_NAV_CATEGORY_SELECT_002 | Öffnen der Kategorie Schokoladendrops |
| TC_FILTER_WEIGHT_APPLY_003 | Filtern der Produkte nach Gewicht |
| TC_SEARCH_KEYWORD_USE_004 | Suche nach einem Produkt |
| TC_CART_ADD_PRODUCT_005 | Produkt in den Warenkorb legen |
| TC_CART_FREE_SHIPPING_THRESHOLD_006 | Prüfung der Grenze für kostenlosen Versand |
| TC_AUTH_LOGIN_VALID_007 | Anmeldung mit einem bestehenden Konto |
| TC_AUTH_REGISTER_NEW_008 | Registrierung eines neuen Kontos |
| TC_CHECKOUT_DELIVERY_LOCKER_009 | Auswahl der Lieferung an eine Paketstation |
| TC_CHECKOUT_GUEST_FORM_010 | Ausfüllen des Bestellformulars als Gast |
| TC_CHECKOUT_INVOICE_B2B_011 | Angabe der Daten für eine Umsatzsteuerrechnung |
| TC_ORDER_SUBMIT_PAYMENT_012 | Absenden einer Bestellung und Weiterleitung zur Zahlung |

Ausführliche Testfälle: [`TestCase_SklepCzekolada_realne.txt`](TestCase_SklepCzekolada_realne.txt) (auf Polnisch).

## Installation

Benötigt wird Python 3.10 oder neuer.

```bash
git clone https://github.com/TechniKsawery/sklepczekolada-test-automation.git
cd sklepczekolada-test-automation
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install chromium
```

## Konfiguration

Die Variablen in der Umgebung oder in einer `.env`-Datei setzen, die Git ignoriert:

```dotenv
SHOP_EMAIL=deine-adresse@example.com
SHOP_PASSWORD=dein-passwort
SHOP_ALLOW_ORDER=0
```

Ohne Zugangsdaten verwendet der Anmeldetest Beispielwerte, die nicht funktionieren müssen.

> ⚠️ **Test 012 kann eine echte Bestellung auslösen.** Standardmäßig ist `SHOP_ALLOW_ORDER` auf `0` gesetzt: Der Test prüft nur das Formular und stoppt vor der Schaltfläche „Kupuję i płacę“ (Kaufen und bezahlen). `1` nur setzen, wenn wirklich bestellt werden soll.

## Ausführen

```bash
python -m pytest tests/ -v                          # alle Tests, ohne Browserfenster
python -m pytest tests/ -v --headed --slowmo 500    # sichtbarer Browser, langsamer
python -m pytest "tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej" -v
```

Chromium ist bereits in `pytest.ini` eingestellt, `--browser chromium` also nicht zusätzlich angeben.

## Autor

Ksawery Bloch, [@TechniKsawery](https://github.com/TechniKsawery)
