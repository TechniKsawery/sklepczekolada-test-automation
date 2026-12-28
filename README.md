# E-commerce test automation: sklepczekolada.pl

🇬🇧 English · 🇵🇱 [Polski](README.pl.md) · 🇩🇪 [Deutsch](README.de.md)

12 end-to-end tests of the live online shop [sklepczekolada.pl](https://sklepczekolada.pl), written in Python with pytest and Playwright. They follow a customer's path: browsing, searching, the cart, an account and checkout.

The tests run against the live shop, so results may depend on its availability and on changes to its interface.

## Scenarios

| ID | Scenario |
|---|---|
| TC_HOME_LOAD_001 | Loading the home page |
| TC_NAV_CATEGORY_SELECT_002 | Opening the chocolate drops category |
| TC_FILTER_WEIGHT_APPLY_003 | Filtering products by weight |
| TC_SEARCH_KEYWORD_USE_004 | Searching for a product |
| TC_CART_ADD_PRODUCT_005 | Adding a product to the cart |
| TC_CART_FREE_SHIPPING_THRESHOLD_006 | Checking the free-shipping threshold |
| TC_AUTH_LOGIN_VALID_007 | Logging in to an existing account |
| TC_AUTH_REGISTER_NEW_008 | Registering a new account |
| TC_CHECKOUT_DELIVERY_LOCKER_009 | Choosing parcel-locker delivery |
| TC_CHECKOUT_GUEST_FORM_010 | Filling in the order form as a guest |
| TC_CHECKOUT_INVOICE_B2B_011 | Entering VAT invoice details |
| TC_ORDER_SUBMIT_PAYMENT_012 | Submitting an order and the payment redirect |

Detailed test cases: [`TestCase_SklepCzekolada_realne.txt`](TestCase_SklepCzekolada_realne.txt) (in Polish).

## Installation

You need Python 3.10 or newer.

```bash
git clone https://github.com/TechniKsawery/sklepczekolada-test-automation.git
cd sklepczekolada-test-automation
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install chromium
```

## Configuration

Set the variables in your environment or in a `.env` file, which Git ignores:

```dotenv
SHOP_EMAIL=your-address@example.com
SHOP_PASSWORD=your-password
SHOP_ALLOW_ORDER=0
```

Without credentials the login test uses sample values, which do not have to work.

> ⚠️ **Test 012 can place a real order.** By default `SHOP_ALLOW_ORDER` is `0`: the test checks only the form and stops before the "Kupuję i płacę" (buy and pay) button. Set `1` only if you really want to place an order.

## Running

```bash
python -m pytest tests/ -v                          # all tests, no browser window
python -m pytest tests/ -v --headed --slowmo 500    # visible browser, slower
python -m pytest "tests/test_sklepczekolada.py::test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej" -v
```

Chromium is already set in `pytest.ini`, so do not add `--browser chromium`.

## Author

Ksawery Bloch, [@TechniKsawery](https://github.com/TechniKsawery)
