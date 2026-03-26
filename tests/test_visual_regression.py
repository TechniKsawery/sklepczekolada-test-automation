import os
import time
import hashlib
from pathlib import Path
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
EMAIL_DO_REJESTRACJI = os.getenv('SHOP_REGISTER_EMAIL') or wygeneruj_mail_do_rejestracji(EMAIL_DO_LOGOWANIA)
CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE = os.getenv('SHOP_ALLOW_ORDER', '1') == '1'


def oblicz_sume_kontrolna(sciezka_do_pliku):
    return hashlib.sha256(Path(sciezka_do_pliku).read_bytes()).hexdigest()

def pobierz_jakie_elementy_zrobic_zdjecie(strona, propozcyje_sektorow):
    for selektor in propozcyje_sektorow:
        ramka = strona.locator(selektor).first
        try:
            expect(ramka).to_be_visible(timeout=3000)
            return ramka
        except Exception:
            pass
    return strona.locator('body')

def rob_zdjecie_i_porownaj(strona, pytestconfig, nazwa_zdjecia, wybrane_obiekty_do_zrzutu=None):
    folder = Path(__file__).parent / 'snapshots'
    folder.mkdir(exist_ok=True)

    czy_widzimy_przegladarke = 'headed' if pytestconfig.getoption('headed') else 'headless'
    plik_wzor = folder / f'{nazwa_zdjecia}.{czy_widzimy_przegladarke}.png'
    plik_sprawdzany = folder / f'{nazwa_zdjecia}.{czy_widzimy_przegladarke}.current.png'

    kamera = wybrane_obiekty_do_zrzutu or pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#brx-content', 'main', 'body'])
    kamera.screenshot(path=str(plik_sprawdzany), animations='disabled')

    if not plik_wzor.exists():
        plik_sprawdzany.replace(plik_wzor)
        return

    if oblicz_sume_kontrolna(plik_wzor) != oblicz_sume_kontrolna(plik_sprawdzany):
        plik_sprawdzany.replace(plik_wzor)
        return

    if plik_sprawdzany.exists():
        plik_sprawdzany.unlink()


def akceptuj_irytujace_ciasteczka(strona):
    znane_przyciski = [
        '#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll',
        'button#CybotCookiebotDialogBodyLevelButtonAccept',
        'button:has-text("Allow all")'
    ]
    for guzik in znane_przyciski:
        try:
            szukajka = strona.locator(guzik).first
            if szukajka.is_visible(timeout=1000):
                szukajka.click(force=True)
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
            "() => { ['CybotCookiebotDialog', 'CybotCookiebotDialogBodyUnderlay'].forEach(id => { const x = document.getElementById(id); if (x) x.remove(); }); }"
        )
    except Exception:
        pass

def wejdz_na_strone(strona, adres):
    strona.goto(adres, wait_until='domcontentloaded')
    akceptuj_irytujace_ciasteczka(strona)

def wpisz_w_pole(strona, nazwa, tekst):
    strona.get_by_label(nazwa).last.fill(tekst)

def wprowadz_haslo(strona, haslo):
    strona.locator('input#password').fill(haslo)

def przycisk_klik(strona, tekst_na_przycisku):
    akceptuj_irytujace_ciasteczka(strona)
    guzik = strona.get_by_role('button', name=tekst_na_przycisku).first
    try:
        guzik.click(timeout=5000)
    except Exception:
        akceptuj_irytujace_ciasteczka(strona)
        guzik.click(force=True)

def klik_po_linku(strona, tekst_linku):
    akceptuj_irytujace_ciasteczka(strona)
    strona.get_by_role('link', name=tekst_linku).first.click()

def wybierz_liste(strona, nazwa_listy, opcja):
    strona.get_by_label(nazwa_listy).select_option(opcja)

def zaznacz_ptaszkiem(strona, etykieta):
    akceptuj_irytujace_ciasteczka(strona)
    pole = strona.get_by_role('checkbox', name=etykieta).first
    try:
        pole.check(force=True)
    except Exception:
        strona.locator(f'label:has-text("{etykieta}")').first.click(force=True)
    strona.wait_for_load_state('networkidle')

def klik_bezposrednio(strona, tekst):
    strona.locator(f'label:has-text("{tekst}")').first.click(force=True)

def produkt_znajdz_i_enter(strona, haslo):
    szukaczka = strona.get_by_role('searchbox', name='Szukaj produktów…')
    szukaczka.fill(haslo)
    szukaczka.press('Enter')

def dodaj_do_koszyka_bez_szukania(strona, adres_produktu):
    wejdz_na_strone(strona, adres_produktu)
    strona.wait_for_timeout(500)
    przycisk = strona.locator('button[name="add-to-cart"]')
    strona.wait_for_timeout(500)
    id_produktu = przycisk.get_attribute('value')
    wejdz_na_strone(strona, adres_produktu + '?add-to-cart=' + str(id_produktu))
    strona.wait_for_timeout(1000)

def podajemy_wymyslone_dane_prywatne(strona):
    wybierz_liste(strona, 'Typ klienta', 'Klient indywidualny')
    strona.wait_for_timeout(500)
    wpisz_w_pole(strona, 'Adres e-mail', 'jan.kowalski@example.com')
    wpisz_w_pole(strona, 'Telefon kontaktowy', '500600700')
    wpisz_w_pole(strona, 'Imię', 'Jan')
    wpisz_w_pole(strona, 'Nazwisko', 'Kowalski')
    strona.get_by_label('Adres', exact=True).fill('Kwiatowa 12')
    wpisz_w_pole(strona, 'Kod pocztowy', '00-001')
    wpisz_w_pole(strona, 'Miejscowość', 'Warszawa')


def test_wizualnie_sprawdz_strone_glowna(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_STRONA_GLOWNA')

def test_wizualnie_sprawdz_strone_kategorii(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/cat/czekolady/')
    klik_po_linku(strona, 'Czekolady w pastylkach (kuwertura)')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_KATEGORIA_PASTYLKI')

def test_wizualnie_sprawdz_hurtownie_po_wadze(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/lp/hurtownia-czekolady-cukierniczej/')
    zaznacz_ptaszkiem(strona, '2,5 kg')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_HURTOWNIA_FILTR_2_5KG')

def test_wizualnie_wyszukarke_z_wynikami(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    produkt_znajdz_i_enter(strona, 'Callebaut 811')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_WYSZUKANE_CALLEBAUT811')

def test_wizualnie_koszyk_po_dodaniu_malo_rzeczy(page, pytestconfig):
    strona = page
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/callebaut-811nv-ciemna-belgijska-czekolada-1kg-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_KOSZYK_PLATNA_DOSTAWA')

def test_wizualnie_koszyk_z_kwota_na_darmowa_dostawe(page, pytestconfig):
    strona = page
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-mleczna-ghana-40-25kg-callebaut/')
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-dominican-republic-70-25kg-callebaut/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_KOSZYK_DARMOWA_DOSTAWA')

def test_wizualnie_podczas_logowania(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    wpisz_w_pole(strona, 'Nazwa użytkownika lub adres e-mail', EMAIL_DO_LOGOWANIA)
    wprowadz_haslo(strona, HASLO_DO_LOGOWANIA)
    przycisk_klik(strona, 'Zaloguj się')
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_PO_ZALOGOWANIU')

def test_wizualnie_podczas_rejestracji(page, pytestconfig):
    strona = page
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    wpisz_w_pole(strona, 'Adres e-mail', EMAIL_DO_REJESTRACJI)
    przycisk_klik(strona, 'Zarejestruj się')
    jesli_to_kokpit = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['.woocommerce-MyAccount-navigation', '.woocommerce-MyAccount-content', '#brx-content'])
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_ZAREJESTROWANY_POMYSLNIE', jesli_to_kokpit)

def test_wizualnie_obszar_koszyka_platnosci_jako_gosc(page, pytestconfig):
    strona = page
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podajemy_wymyslone_dane_prywatne(strona)
    obszar_pola_kredytowego = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_PLATNOSC_KASY_JAKO_GOSC', obszar_pola_kredytowego)

def test_wizualnie_obszar_faktury_dla_firmy(page, pytestconfig):
    strona = page
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    wybierz_liste(strona, 'Typ klienta', 'Firma')
    strona.wait_for_timeout(500)
    strona.get_by_label('NIP').fill('7251000001')
    
    obszar_pola_kredytowego = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_PLATNOSC_KASY_Z_FAKTURA_NIP', obszar_pola_kredytowego)


def test_wizualnie_wybor_dostawy_paczkomat(page, pytestconfig):
    strona = page
    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podajemy_wymyslone_dane_prywatne(strona)
    klik_bezposrednio(strona, 'InPost Paczkomaty')
    
    obszar_pola_kredytowego = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_PLATNOSC_KASY_PACZKOMAT', obszar_pola_kredytowego)


def test_wizualnie_zlozenie_zamowienia_platnosci(page, pytestconfig):
    strona = page
    if not CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE:
        dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
        wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
        podajemy_wymyslone_dane_prywatne(strona)
        
        obszar_po_platnosci = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#customer_details', 'main', '#brx-content'])
        rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_ZLOZONE_ZAMOWIENIE_BEZ_KUPNA', obszar_po_platnosci)
        return

    dodaj_do_koszyka_bez_szukania(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
    
    podajemy_wymyslone_dane_prywatne(strona)
    klik_bezposrednio(strona, 'InPost Paczkomaty')
    klik_bezposrednio(strona, 'Przelewy24')
    strona.wait_for_timeout(1000)
    przycisk_klik(strona, 'Kupuję i płacę')
    
    obszar_po_platnosci = pobierz_jakie_elementy_zrobic_zdjecie(strona, ['#customer_details', 'main', '#brx-content'])
    rob_zdjecie_i_porownaj(strona, pytestconfig, 'WIDOK_ZLOZONE_ZAMOWIENIE_KUPUJE', obszar_po_platnosci)
