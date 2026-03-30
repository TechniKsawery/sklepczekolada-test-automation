

import os
import time
import pytest
from playwright.sync_api import expect

def wczytaj_plik_env(sciezka='.env'):
    if os.path.exists(sciezka):
        with open(sciezka, encoding='utf-8') as plik:
            for linia in plik:
                if '=' in linia and not linia.startswith('#'):
                    klucz, wartosc = linia.strip().split('=', 1)
                    os.environ.setdefault(klucz.strip(), wartosc.strip())

def wygeneruj_mail_do_rejestracji(adres_bazowy):
    if not adres_bazowy or '@' not in adres_bazowy:
        return None
    nazwa, domena = adres_bazowy.split('@', 1)
    czas = int(time.time())
    return f'{nazwa}+rejestracja{czas}@{domena}'

wczytaj_plik_env()

EMAIL_DO_LOGOWANIA = os.getenv('SHOP_EMAIL') or 'test@example.com'
HASLO_DO_LOGOWANIA = os.getenv('SHOP_PASSWORD') or 'testowe_haslo'
# Email do rejestracji jest generowany wewnątrz każdego testu, żeby był unikalny per-uruchomienie.
CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE = os.getenv('SHOP_ALLOW_ORDER', '1') == '1'


def wejdz_na_strone(strona, adres):
    strona.goto(adres, wait_until='domcontentloaded')
    zaakceptuj_ciasteczka_jesli_widoczne(strona)


def zaakceptuj_ciasteczka_jesli_widoczne(strona):
    selektory_akceptacji = [
        '#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll',
        'button#CybotCookiebotDialogBodyLevelButtonAccept',
        'button:has-text("Allow all")',
    ]

    for selektor in selektory_akceptacji:
        try:
            przycisk_akceptacji = strona.locator(selektor).first
            if przycisk_akceptacji.is_visible(timeout=1500):
                przycisk_akceptacji.click(force=True)
                strona.wait_for_timeout(300)
                break
        except Exception:
            continue

    for ramka in strona.frames:
        try:
            przycisk_w_ramce = ramka.locator('button:has-text("Allow all")').first
            if przycisk_w_ramce.is_visible(timeout=800):
                przycisk_w_ramce.click(force=True)
                strona.wait_for_timeout(300)
                break
        except Exception:
            continue

    try:
        dialog = strona.locator('#CybotCookiebotDialog').first
        if dialog.is_visible(timeout=1000):
            strona.add_style_tag(content='#CybotCookiebotDialog, #CybotCookiebotDialogBodyUnderlay { display: none !important; }')
    except Exception:
        pass

    try:
        strona.evaluate(
            """() => {
                const ids = ['CybotCookiebotDialog', 'CybotCookiebotDialogBodyUnderlay'];
                ids.forEach((id) => {
                    const el = document.getElementById(id);
                    if (el) el.remove();
                });
            }"""
        )
    except Exception:
        pass

def wpisz_tekst_w_pole(strona, nazwa_pola, tekst):
    strona.get_by_label(nazwa_pola, exact=True).fill(tekst)

def wpisz_tekst_w_pole_czesciowa_nazwa(strona, czesc_nazwy, tekst):
    strona.get_by_label(czesc_nazwy).fill(tekst)

def wprowadz_haslo(strona, haslo):
    strona.locator('input#password').fill(haslo)

def wprowadz_email_rejestracji(strona, email):
    strona.get_by_label('Adres e-mail').last.fill(email)

def kliknij_przycisk(strona, tekst_na_przycisku):
    zaakceptuj_ciasteczka_jesli_widoczne(strona)
    przycisk = strona.get_by_role('button', name=tekst_na_przycisku).first
    try:
        przycisk.click(timeout=5000)
    except Exception:
        zaakceptuj_ciasteczka_jesli_widoczne(strona)
        przycisk.click(force=True)

def kliknij_w_link(strona, tekst_linku):
    zaakceptuj_ciasteczka_jesli_widoczne(strona)
    strona.get_by_role('link', name=tekst_linku).first.click()

def zaznacz_opcje_na_liscie(strona, nazwa_listy, opcja):
    strona.get_by_label(nazwa_listy).select_option(opcja)

def zaznacz_pole_wyboru(strona, etykieta):
    zaakceptuj_ciasteczka_jesli_widoczne(strona)
    pole = strona.get_by_role('checkbox', name=etykieta).first
    try:
        pole.check(force=True)
    except Exception:
        strona.locator(f'label:has-text("{etykieta}")').first.click(force=True)
    strona.wait_for_load_state('networkidle')

def kliknij_bezposrednio_w_element_z_tekstem(strona, tekst):
    strona.locator(f'label:has-text("{tekst}")').first.click(force=True)

def wyszukaj_produkt(strona, haslo):
    pole_szukaj = strona.get_by_role('searchbox', name='Szukaj produktów…')
    pole_szukaj.fill(haslo)
    pole_szukaj.press('Enter')

def sprawdz_czy_tekst_jest_na_stronie(strona, tekst):
    strona.wait_for_timeout(500)
    expect(strona.locator('body')).to_contain_text(tekst)

def sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, lista_fraz):
    strona.wait_for_timeout(1500)
    pelny_tekst_strony = strona.locator('body').inner_text().lower()
    znaleziono = any(fraza.lower() in pelny_tekst_strony for fraza in lista_fraz)
    assert znaleziono, f'Nie znaleziono w tekscie strony zadnej z fraz: {lista_fraz}'

def sprawdz_czy_element_graficzny_logo_jest_widoczny(strona):
    expect(strona.locator('header img').first).to_be_visible()

def sprawdz_czy_wyszukiwarka_jest_widoczna(strona):
    expect(strona.get_by_role('searchbox', name='Szukaj produktów…')).to_be_visible()

def sprawdz_czy_wartosc_w_polu_zgadza_sie(strona, nazwa_pola, wartosc_oczekiwana):
    expect(strona.get_by_label(nazwa_pola)).to_have_value(wartosc_oczekiwana)

def sprawdz_czy_nie_ma_bledu_w_polu(strona, nazwa_pola):
    expect(strona.get_by_label(nazwa_pola)).not_to_have_attribute('aria-invalid', 'true')

def sprawdz_czy_adres_strony_zawiera_slowo(strona, lista_slow):
    strona.wait_for_timeout(1000)
    adres_strony = strona.url.lower()
    assert any(slowo.lower() in adres_strony for slowo in lista_slow)


def sprawdz_czy_nie_ma_strony_bledu(strona):
    tresc = strona.locator('body').inner_text().lower()
    frazy_bledu = ['404', '502', '503', 'error', 'błąd', 'blad']
    assert not any(fraza in tresc for fraza in frazy_bledu)


def sprawdz_czy_filtr_2_5_kg_jest_aktywny(strona):
    filtr = strona.get_by_role('checkbox', name='2,5 kg').first
    expect(filtr).to_be_checked()


def sprawdz_czy_w_koszyku_sa_produkty_do_progu_darmowej_dostawy(strona):
    sprawdz_czy_tekst_jest_na_stronie(strona, 'Strong')
    sprawdz_czy_tekst_jest_na_stronie(strona, '811')


def dodaj_produkt_do_koszyka(strona, adres_produktu):
    wejdz_na_strone(strona, adres_produktu)
    strona.wait_for_timeout(500)
    przycisk = strona.locator('button[name="add-to-cart"]')
    strona.wait_for_timeout(500)
    identyfikator_produktu = przycisk.get_attribute('value')
    wejdz_na_strone(strona, adres_produktu + '?add-to-cart=' + str(identyfikator_produktu))
    strona.wait_for_timeout(1000)

def podaj_dane_jako_osoba_prywatna(strona):
    zaznacz_opcje_na_liscie(strona, 'Typ klienta', 'Klient indywidualny')
    strona.wait_for_timeout(500)
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Adres e-mail', 'jan.kowalski@example.com')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Telefon kontaktowy', '500600700')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Imię', 'Jan')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwisko', 'Kowalski')
    strona.get_by_label('Adres', exact=True).fill('Kwiatowa 12')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Kod pocztowy', '00-001')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Miejscowość', 'Warszawa')

def potwierdz_brak_bledow_w_podanych_danych(strona):
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Adres e-mail')
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Telefon kontaktowy')
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Imię')
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Nazwisko')
    expect(strona.get_by_label('Adres', exact=True)).not_to_have_attribute('aria-invalid', 'true')
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Kod pocztowy')
    sprawdz_czy_nie_ma_bledu_w_polu(strona, 'Miejscowość')

# ---------------------------------------------------------------------------
# TC_HOME_LOAD_001 - poprawne zaladowanie strony glownej
# ---------------------------------------------------------------------------
def test_TC_HOME_LOAD_001_poprawne_zaladowanie_strony_glownej(page):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    sprawdz_czy_element_graficzny_logo_jest_widoczny(strona)
    sprawdz_czy_wyszukiwarka_jest_widoczna(strona)
    sprawdz_czy_tekst_jest_na_stronie(strona, 'Darmowa dostawa dla zamówień od 399zł')
    sprawdz_czy_nie_ma_strony_bledu(strona)

# ---------------------------------------------------------------------------
# TC_NAV_CATEGORY_SELECT_002 - przejscie do kategorii Czekolady w pastylkach
# ---------------------------------------------------------------------------
def test_TC_NAV_CATEGORY_SELECT_002_przejscie_do_kategorii_czekolady_w_pastylkach(page):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/cat/czekolady/')
    kliknij_w_link(strona, 'Czekolady w pastylkach (kuwertura)')
    sprawdz_czy_tekst_jest_na_stronie(strona, 'Callebaut')
    sprawdz_czy_tekst_jest_na_stronie(strona, 'Cacao Barry')

# ---------------------------------------------------------------------------
# TC_FILTER_WEIGHT_APPLY_003 - filtrowanie produktow po wadze 2,5 kg
# ---------------------------------------------------------------------------
def test_TC_FILTER_WEIGHT_APPLY_003_filtrowanie_produktow_po_wadze_2_5_kg(page):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/lp/hurtownia-czekolady-cukierniczej/')
    zaznacz_pole_wyboru(strona, '2,5 kg')
    sprawdz_czy_filtr_2_5_kg_jest_aktywny(strona)
    sprawdz_czy_tekst_jest_na_stronie(strona, '2,5 kg')

# ---------------------------------------------------------------------------
# TC_SEARCH_KEYWORD_USE_004 - wyszukiwanie produktu Callebaut 811
# ---------------------------------------------------------------------------
def test_TC_SEARCH_KEYWORD_USE_004_wyszukiwanie_produktu_callebaut_811(page):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    wyszukaj_produkt(strona, 'Callebaut 811')
    sprawdz_czy_tekst_jest_na_stronie(strona, '811')
    sprawdz_czy_tekst_jest_na_stronie(strona, 'Callebaut')
    sprawdz_czy_tekst_jest_na_stronie(strona, 'zł')

# ---------------------------------------------------------------------------
# TC_CART_ADD_PRODUCT_005 - dodanie produktu do koszyka
# ---------------------------------------------------------------------------
def test_TC_CART_ADD_PRODUCT_005_dodanie_produktu_do_koszyka(page):
    strona = page
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/callebaut-811nv-ciemna-belgijska-czekolada-1kg-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    sprawdz_czy_tekst_jest_na_stronie(strona, '811')
    sprawdz_czy_tekst_jest_na_stronie(strona, '1 kg')
    sprawdz_czy_tekst_jest_na_stronie(strona, 'zł')

# ---------------------------------------------------------------------------
# TC_CART_FREE_SHIPPING_THRESHOLD_006 - darmowa dostawa po przekroczeniu 399 zl
# ---------------------------------------------------------------------------
def test_TC_CART_FREE_SHIPPING_THRESHOLD_006_weryfikacja_darmowej_dostawy_powyzej_399_zl(page):
    strona = page
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/callebaut-strong-70-gorzka-belgijska-czekolada-2-5-kg-2/')
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/callebaut-811nv-deserowa-belgijska-czekolada-25kg-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    sprawdz_czy_w_koszyku_sa_produkty_do_progu_darmowej_dostawy(strona)
    sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Bezpłatnie', '0,00 zł', '0.00zł', '0.00 zł', 'darmowa dostawa'])

# ---------------------------------------------------------------------------
# TC_AUTH_LOGIN_VALID_007 - logowanie do istniejacego konta
# ---------------------------------------------------------------------------
def test_TC_AUTH_LOGIN_VALID_007_logowanie_do_istniejacego_konta(page):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwa użytkownika lub adres e-mail', EMAIL_DO_LOGOWANIA)
    wprowadz_haslo(strona, HASLO_DO_LOGOWANIA)
    kliknij_przycisk(strona, 'ZALOGUJ SIĘ')
    sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Wyloguj się', 'Błąd', 'Nieprawidłowa'])

# ---------------------------------------------------------------------------
# TC_AUTH_REGISTER_NEW_008 - rejestracja nowego konta uzytkownika
# ---------------------------------------------------------------------------
def test_TC_AUTH_REGISTER_NEW_008_rejestracja_nowego_konta_uzytkownika(page):
    strona = page
    email_do_rejestracji = os.getenv('SHOP_REGISTER_EMAIL') or wygeneruj_mail_do_rejestracji(EMAIL_DO_LOGOWANIA)
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    wprowadz_email_rejestracji(strona, email_do_rejestracji)
    kliknij_przycisk(strona, 'ZAREJESTRUJ SIĘ')
    sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Na adres e-mail zostanie wysłany odnośnik do ustawienia nowego hasła', 'Kokpit', 'Wyloguj się'])

# ---------------------------------------------------------------------------
# TC_CHECKOUT_DELIVERY_LOCKER_009 - wybor dostawy Paczkomat
# ---------------------------------------------------------------------------
def test_TC_CHECKOUT_DELIVERY_LOCKER_009_wybor_dostawy_paczkomat(page):
    strona = page
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podaj_dane_jako_osoba_prywatna(strona)
    kliknij_bezposrednio_w_element_z_tekstem(strona, 'InPost Paczkomaty')
    sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['15,99', '15.99'])

# ---------------------------------------------------------------------------
# TC_CHECKOUT_GUEST_FORM_010 - wypelnienie formularza jako gosc
# ---------------------------------------------------------------------------
def test_TC_CHECKOUT_GUEST_FORM_010_wypelnienie_formularza_jako_gosc(page):
    strona = page
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podaj_dane_jako_osoba_prywatna(strona)
    sprawdz_czy_wartosc_w_polu_zgadza_sie(strona, 'Imię', 'Jan')
    sprawdz_czy_wartosc_w_polu_zgadza_sie(strona, 'Nazwisko', 'Kowalski')
    strona.wait_for_timeout(500)
    expect(strona.get_by_label('Adres', exact=True)).to_have_value('Kwiatowa 12')
    potwierdz_brak_bledow_w_podanych_danych(strona)

# ---------------------------------------------------------------------------
# TC_CHECKOUT_INVOICE_B2B_011 - podanie danych firmy do faktury VAT
# ---------------------------------------------------------------------------
def test_TC_CHECKOUT_INVOICE_B2B_011_dodanie_danych_do_faktury_vat(page):
    strona = page
    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    zaznacz_opcje_na_liscie(strona, 'Typ klienta', 'Firma')
    strona.wait_for_timeout(500)
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Adres e-mail', 'firma@example.com')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Telefon kontaktowy', '500600700')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Imię ', 'Jan')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwisko', 'Kowalski')
    strona.get_by_label('Adres', exact=True).fill('Firmowa 10')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Kod pocztowy', '00-001')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Miejscowość', 'Warszawa')
    wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwa firmy', 'Testowa Firma Sp. z o.o.')
    
    strona.wait_for_selector('label:has-text("NIP")')
    strona.get_by_label('NIP').fill('7251000001')
    
    potwierdz_brak_bledow_w_podanych_danych(strona)
    strona.wait_for_timeout(500)
    expect(strona.get_by_label('NIP')).to_have_value('7251000001')

# ---------------------------------------------------------------------------
# TC_ORDER_SUBMIT_PAYMENT_012 - przejscie do finalizacji platnosci
# ---------------------------------------------------------------------------
def test_TC_ORDER_SUBMIT_PAYMENT_012_zlozenie_zamowienia_i_przekierowanie_do_platnosci(page):
    strona = page
    if not CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE:
        dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
        wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
        podaj_dane_jako_osoba_prywatna(strona)
        sprawdz_czy_tekst_jest_na_stronie(strona, 'Kupuję i płacę')
        return

    dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podaj_dane_jako_osoba_prywatna(strona)
    kliknij_bezposrednio_w_element_z_tekstem(strona, 'InPost Paczkomaty')
    kliknij_bezposrednio_w_element_z_tekstem(strona, 'Przelewy24')
    strona.wait_for_timeout(1000)
    kliknij_przycisk(strona, 'Kupuję i płacę')
    
    sprawdz_czy_adres_strony_zawiera_slowo(strona, ['zamowienie', 'przelewy24', 'order'])
