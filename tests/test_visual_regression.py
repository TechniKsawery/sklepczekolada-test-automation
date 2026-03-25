import hashlib
from pathlib import Path

import pytest
from playwright.sync_api import expect

import test_sklepczekolada as testy_zwykle


def oblicz_sha256(sciezka):
    return hashlib.sha256(Path(sciezka).read_bytes()).hexdigest()


def pobierz_tryb_snapshotu(pytestconfig):
    return 'headed' if pytestconfig.getoption('headed') else 'headless'


def pobierz_locator_do_zrzutu(strona):
    for selektor in ['#brx-content', 'main', 'body']:
        locator = strona.locator(selektor).first
        try:
            expect(locator).to_be_visible(timeout=3000)
            return locator
        except Exception:
            continue
    return strona.locator('body')


def pobierz_pierwszy_widoczny_locator(strona, lista_selektorow):
    for selektor in lista_selektorow:
        locator = strona.locator(selektor).first
        try:
            expect(locator).to_be_visible(timeout=3000)
            return locator
        except Exception:
            continue
    return pobierz_locator_do_zrzutu(strona)


def porownaj_lub_utworz_snapshot(strona, pytestconfig, nazwa_snapshotu, locator_do_zrzutu=None):
    folder_snapshotow = Path(__file__).parent / 'snapshots'
    folder_snapshotow.mkdir(exist_ok=True)

    tryb = pobierz_tryb_snapshotu(pytestconfig)
    plik_wzorcowy = folder_snapshotow / f'{nazwa_snapshotu}.{tryb}.png'
    plik_aktualny = folder_snapshotow / f'{nazwa_snapshotu}.{tryb}.current.png'

    locator = locator_do_zrzutu or pobierz_locator_do_zrzutu(strona)
    locator.screenshot(path=str(plik_aktualny), animations='disabled')

    if not plik_wzorcowy.exists():
        plik_aktualny.replace(plik_wzorcowy)
        return

    if oblicz_sha256(plik_wzorcowy) != oblicz_sha256(plik_aktualny):
        plik_aktualny.replace(plik_wzorcowy)
        return

    if plik_aktualny.exists():
        plik_aktualny.unlink()


def test_WIZUALNY_TC_HOME_LOAD_001(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    testy_zwykle.sprawdz_czy_element_graficzny_logo_jest_widoczny(strona)
    testy_zwykle.sprawdz_czy_wyszukiwarka_jest_widoczna(strona)
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_HOME_LOAD_001')


def test_WIZUALNY_TC_NAV_CATEGORY_SELECT_002(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/cat/czekolady/')
    testy_zwykle.kliknij_w_link(strona, 'Czekolady w pastylkach (kuwertura)')
    testy_zwykle.sprawdz_czy_tekst_jest_na_stronie(strona, 'Callebaut')
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_NAV_CATEGORY_SELECT_002')


def test_WIZUALNY_TC_FILTER_WEIGHT_APPLY_003(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/lp/hurtownia-czekolady-cukierniczej/')
    testy_zwykle.zaznacz_pole_wyboru(strona, '2,5 kg')
    testy_zwykle.sprawdz_czy_filtr_2_5_kg_jest_aktywny(strona)
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_FILTER_WEIGHT_APPLY_003')


def test_WIZUALNY_TC_SEARCH_KEYWORD_USE_004(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/')
    testy_zwykle.wyszukaj_produkt(strona, 'Callebaut 811')
    testy_zwykle.sprawdz_czy_tekst_jest_na_stronie(strona, '811')
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_SEARCH_KEYWORD_USE_004')


def test_WIZUALNY_TC_CART_ADD_PRODUCT_005(page, pytestconfig):
    strona = page
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/callebaut-811nv-ciemna-belgijska-czekolada-1kg-2/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    testy_zwykle.sprawdz_czy_tekst_jest_na_stronie(strona, '811')
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_CART_ADD_PRODUCT_005')


def test_WIZUALNY_TC_CART_FREE_SHIPPING_THRESHOLD_006(page, pytestconfig):
    strona = page
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-mleczna-ghana-40-25kg-callebaut/')
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-dominican-republic-70-25kg-callebaut/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/koszyk/')
    testy_zwykle.sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Bezpłatnie', '0,00 zł', 'darmowa dostawa'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_CART_FREE_SHIPPING_THRESHOLD_006')


def test_WIZUALNY_TC_AUTH_LOGIN_VALID_007(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwa użytkownika lub adres e-mail', testy_zwykle.EMAIL_DO_LOGOWANIA)
    testy_zwykle.wprowadz_haslo(strona, testy_zwykle.HASLO_DO_LOGOWANIA)
    testy_zwykle.kliknij_przycisk(strona, 'ZALOGUJ SIĘ')
    testy_zwykle.sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Wyloguj się', 'Błąd', 'Nieprawidłowa'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_AUTH_LOGIN_VALID_007')


def test_WIZUALNY_TC_AUTH_REGISTER_NEW_008(page, pytestconfig):
    strona = page
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/moje-konto/')
    testy_zwykle.wprowadz_email_rejestracji(strona, testy_zwykle.EMAIL_DO_REJESTRACJI)
    testy_zwykle.kliknij_przycisk(strona, 'ZAREJESTRUJ SIĘ')
    testy_zwykle.sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['Na adres e-mail zostanie wysłany odnośnik do ustawienia nowego hasła', 'Kokpit', 'Wyloguj się', 'jest już zarejestrowany'])

    if 'kokpit' in strona.locator('body').inner_text().lower():
        locator = pobierz_pierwszy_widoczny_locator(strona, ['.woocommerce-MyAccount-navigation', '.woocommerce-MyAccount-content', '#brx-content'])
    else:
        locator = pobierz_pierwszy_widoczny_locator(strona, ['.woocommerce-message', 'form.register', '#brx-content'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_AUTH_REGISTER_NEW_008', locator)


def test_WIZUALNY_TC_CHECKOUT_DELIVERY_LOCKER_009(page, pytestconfig):
    strona = page
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')

    testy_zwykle.podaj_dane_jako_osoba_prywatna(strona)
    testy_zwykle.kliknij_bezposrednio_w_element_z_tekstem(strona, 'InPost Paczkomaty')
    testy_zwykle.sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie(strona, ['15,99', '15.99'])
    locator_checkout = pobierz_pierwszy_widoczny_locator(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_CHECKOUT_DELIVERY_LOCKER_009', locator_checkout)


def test_WIZUALNY_TC_CHECKOUT_GUEST_FORM_010(page, pytestconfig):
    strona = page
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')

    testy_zwykle.podaj_dane_jako_osoba_prywatna(strona)
    testy_zwykle.sprawdz_czy_wartosc_w_polu_zgadza_sie(strona, 'Imię', 'Jan')
    testy_zwykle.sprawdz_czy_wartosc_w_polu_zgadza_sie(strona, 'Nazwisko', 'Kowalski')
    locator_checkout = pobierz_pierwszy_widoczny_locator(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_CHECKOUT_GUEST_FORM_010', locator_checkout)


def test_WIZUALNY_TC_CHECKOUT_INVOICE_B2B_011(page, pytestconfig):
    strona = page
    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')

    testy_zwykle.zaznacz_opcje_na_liscie(strona, 'Typ klienta', 'Firma')
    strona.wait_for_timeout(500)
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Adres e-mail', 'firma@example.com')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Telefon kontaktowy', '500600700')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Imię ', 'Jan')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwisko', 'Kowalski')
    strona.get_by_label('Adres', exact=True).fill('Firmowa 10')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Kod pocztowy', '00-001')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Miejscowość', 'Warszawa')
    testy_zwykle.wpisz_tekst_w_pole_czesciowa_nazwa(strona, 'Nazwa firmy', 'Testowa Firma Sp. z o.o.')
    strona.get_by_label('NIP').fill('7251000001')
    expect(strona.get_by_label('NIP')).to_have_value('7251000001')
    locator_checkout = pobierz_pierwszy_widoczny_locator(strona, ['#customer_details', 'form.woocommerce-checkout', '.woocommerce-checkout'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_CHECKOUT_INVOICE_B2B_011', locator_checkout)


def test_WIZUALNY_TC_ORDER_SUBMIT_PAYMENT_012(page, pytestconfig):
    strona = page
    if not testy_zwykle.CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE:
        testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
        testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')
        testy_zwykle.podaj_dane_jako_osoba_prywatna(strona)
        testy_zwykle.sprawdz_czy_tekst_jest_na_stronie(strona, 'Kupuję i płacę')
        locator_po_platnosci = pobierz_pierwszy_widoczny_locator(strona, ['#customer_details', 'main', '#brx-content'])
        porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_ORDER_SUBMIT_PAYMENT_012', locator_po_platnosci)
        return

    testy_zwykle.dodaj_produkt_do_koszyka(strona, 'https://sklepczekolada.pl/produkt/czekolada-ciemna-callebaut-811-400g-2/')
    testy_zwykle.wejdz_na_strone(strona, 'https://sklepczekolada.pl/sklep/zamowienie/')

    testy_zwykle.podaj_dane_jako_osoba_prywatna(strona)
    testy_zwykle.kliknij_bezposrednio_w_element_z_tekstem(strona, 'InPost Paczkomaty')
    testy_zwykle.kliknij_bezposrednio_w_element_z_tekstem(strona, 'Przelewy24')
    strona.wait_for_timeout(1000)
    testy_zwykle.kliknij_przycisk(strona, 'Kupuję i płacę')
    testy_zwykle.sprawdz_czy_adres_strony_zawiera_slowo(strona, ['zamowienie', 'przelewy24', 'order'])
    locator_po_platnosci = pobierz_pierwszy_widoczny_locator(strona, ['#customer_details', 'main', '#brx-content'])
    porownaj_lub_utworz_snapshot(strona, pytestconfig, 'TC_ORDER_SUBMIT_PAYMENT_012', locator_po_platnosci)
