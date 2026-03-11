import os
import re

import pytest
from playwright.sync_api import expect


email_do_logowania = os.getenv('SHOP_EMAIL')
haslo_do_logowania = os.getenv('SHOP_PASSWORD')
email_do_rejestracji = os.getenv('SHOP_REGISTER_EMAIL')
czy_robic_prawdziwe_zamowienie = os.getenv('SHOP_ALLOW_ORDER') == '1'


def zamknij_cookie(page):
    try:
        page.add_style_tag(content='#CybotCookiebotDialog, #CybotCookiebotDialogBodyUnderlay { display: none !important; }')
    except Exception:
        pass

    try:
        page.get_by_role('button', name='Allow all').click(force=True)
    except Exception:
        pass

    try:
        page.get_by_role('button', name='Zezwól na wszystkie').click(force=True)
    except Exception:
        pass

    try:
        page.locator('#CybotCookiebotDialog').evaluate_all('elements => elements.forEach(element => element.remove())')
    except Exception:
        pass

    try:
        page.locator('#CybotCookiebotDialogBodyUnderlay').evaluate_all('elements => elements.forEach(element => element.remove())')
    except Exception:
        pass


def dodaj_produkt(page, url):
    page.goto(url, wait_until='domcontentloaded')
    zamknij_cookie(page)
    id_produktu = page.locator('button[name="add-to-cart"]').get_attribute('value')
    page.goto(url + '?add-to-cart=' + id_produktu, wait_until='domcontentloaded')
    zamknij_cookie(page)


def wpisz_dane_goscia(page):
    page.get_by_label('Typ klienta').select_option('Klient indywidualny')
    page.get_by_label('Adres e-mail').fill('jan.kowalski@example.com')
    page.get_by_label('Telefon kontaktowy').fill('500600700')
    page.get_by_label('Imię').fill('Jan')
    page.get_by_label('Nazwisko').fill('Kowalski')
    page.get_by_label('Adres', exact=True).fill('Kwiatowa 12')
    page.get_by_label('Kod pocztowy').fill('00-001')
    page.get_by_label('Miejscowość').fill('Warszawa')


def test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej(page):
    page.goto('https://sklepczekolada.pl/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    expect(page.locator('header img').first).to_be_visible()
    expect(page.get_by_role('searchbox', name='Szukaj produktów…')).to_be_visible()
    expect(page.locator('body')).to_contain_text('Darmowa dostawa dla zamówień od 399zł')


def test_TC_NAV_CATEGORY_SELECT_002_przejscie_do_kategorii_czekolady_w_pastylkach(page):
    page.goto('https://sklepczekolada.pl/cat/czekolady/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_role('link', name='Czekolady w pastylkach (kuwertura)').first.click()
    expect(page.locator('body')).to_contain_text('Callebaut')
    expect(page.locator('body')).to_contain_text('Cacao Barry')


def test_TC_FILTER_WEIGHT_APPLY_003_filtrowanie_produktow_po_wadze_2_5_kg(page):
    page.goto('https://sklepczekolada.pl/lp/hurtownia-czekolady-cukierniczej/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_role('checkbox', name=re.compile(r'2,5 kg')).first.check(force=True)
    page.wait_for_load_state('networkidle')
    expect(page.get_by_role('heading', level=4).filter(has_text='2,5 kg').first).to_be_visible()


def test_TC_SEARCH_KEYWORD_USE_004_wyszukiwanie_produktu_callebaut_811(page):
    page.goto('https://sklepczekolada.pl/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_role('searchbox', name='Szukaj produktów…').fill('Callebaut 811')
    page.get_by_role('searchbox', name='Szukaj produktów…').press('Enter')
    expect(page.locator('body')).to_contain_text('811')
    expect(page.locator('body')).to_contain_text('Callebaut')
    expect(page.locator('body')).to_contain_text('zł')


def test_TC_CART_ADD_PRODUCT_005_dodanie_produktu_do_koszyka(page):
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/callebaut-811nv-ciemna-belgijska-czekolada-1kg-2/')
    page.goto('https://sklepczekolada.pl/sklep/koszyk/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    expect(page.locator('body')).to_contain_text('811')
    expect(page.locator('body')).to_contain_text('1 kg')
    expect(page.locator('body')).to_contain_text('zł')


def test_TC_CART_FREE_SHIPPING_THRESHOLD_006_weryfikacja_darmowej_dostawy_powyzej_399_zl(page):
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-mleczna-ghana-40-25kg-callebaut/')
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-dominican-republic-70-25kg-callebaut/')
    page.goto('https://sklepczekolada.pl/sklep/koszyk/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    expect(page.locator('body')).to_contain_text('darmowa dostawa')
    expect(page.locator('body')).to_contain_text('0,00 zł')


def test_TC_AUTH_LOGIN_VALID_007_logowanie_do_istniejacego_konta(page):
    if not email_do_logowania or not haslo_do_logowania:
        pytest.skip('brak danych do logowania')

    page.goto('https://sklepczekolada.pl/sklep/moje-konto/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_label('Nazwa użytkownika lub adres e-mail').fill(email_do_logowania)
    page.get_by_label('Hasło', exact=False).fill(haslo_do_logowania)
    page.get_by_role('button', name='ZALOGUJ SIĘ').click()
    expect(page.locator('body')).to_contain_text('Wyloguj się')


def test_TC_AUTH_REGISTER_NEW_008_rejestracja_nowego_konta_uzytkownika(page):
    if not email_do_rejestracji:
        pytest.skip('brak maila do rejestracji')

    page.goto('https://sklepczekolada.pl/sklep/moje-konto/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_label('Adres e-mail').last.fill(email_do_rejestracji)
    page.get_by_role('button', name='ZAREJESTRUJ SIĘ').click()
    expect(page.locator('body')).to_contain_text('e-mail')


def test_TC_CHECKOUT_DELIVERY_LOCKER_009_wybor_dostawy_paczkomat(page):
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    page.goto('https://sklepczekolada.pl/sklep/zamowienie/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    wpisz_dane_goscia(page)
    page.get_by_role('radio', name=re.compile(r'InPost Paczkomaty 24/7')).check(force=True)
    expect(page.locator('body')).to_contain_text(re.compile(r'15[\.,]99'))


def test_TC_CHECKOUT_GUEST_FORM_010_wypelnienie_formularza_jako_gosc(page):
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    page.goto('https://sklepczekolada.pl/sklep/zamowienie/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    wpisz_dane_goscia(page)
    expect(page.get_by_label('Imię')).to_have_value('Jan')
    expect(page.get_by_label('Nazwisko')).to_have_value('Kowalski')
    expect(page.get_by_label('Adres', exact=True)).to_have_value('Kwiatowa 12')


def test_TC_CHECKOUT_INVOICE_B2B_011_dodanie_danych_do_faktury_vat(page):
    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    page.goto('https://sklepczekolada.pl/sklep/zamowienie/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    page.get_by_label('Typ klienta').select_option('Firma')
    page.get_by_label('Adres e-mail').fill('firma@example.com')
    page.get_by_label('Telefon kontaktowy').fill('500600700')
    page.get_by_label('Imię').fill('Jan')
    page.get_by_label('Nazwisko').fill('Kowalski')
    page.get_by_label('Adres', exact=True).fill('Firmowa 10')
    page.get_by_label('Kod pocztowy').fill('00-001')
    page.get_by_label('Miejscowość').fill('Warszawa')
    page.get_by_label('Nazwa firmy').fill('Testowa Firma Sp. z o.o.')
    page.get_by_label('NIP').fill('7251000001')
    expect(page.get_by_label('NIP')).to_have_value('7251000001')


def test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci(page):
    if not czy_robic_prawdziwe_zamowienie:
        pytest.skip('brak zgody na prawdziwe zamowienie')

    dodaj_produkt(page, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    page.goto('https://sklepczekolada.pl/sklep/zamowienie/', wait_until='domcontentloaded')
    zamknij_cookie(page)
    wpisz_dane_goscia(page)
    page.get_by_role('radio', name=re.compile(r'InPost Paczkomaty 24/7')).check(force=True)
    page.get_by_role('radio', name=re.compile(r'Przelewy24')).check(force=True)
    page.get_by_role('button', name='Kupuję i płacę').click()
    assert 'zamowienie' in page.url or 'przelewy24' in page.url or 'order' in page.url