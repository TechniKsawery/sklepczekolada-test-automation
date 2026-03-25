# SklepCzekolada.pl - proste wyjasnienie projektu testowego

Ten README jest napisany dla Ciebie pod prezentacje.
Ma dwa cele:
1. Pokazac jak uruchomic projekt krok po kroku na Windows.
2. Wyjasnic kod prostym jezykiem, tak zeby latwo bylo opowiedziec co sie dzieje.

## Co jest w naszym projekcie

U nas sa dwa typy testow:
1. Testy zwykle: tests/test_sklepczekolada.py
2. Testy wizualne: tests/test_visual_regression.py

Mapa scenariuszy TC:
1. TC_001-TC_012 sa pokryte testami zwyklymi.
2. Te same scenariusze sa pokryte testami wizualnymi.

## Wymagania

1. Python 3.10+
2. Windows PowerShell
3. Internet

## Uruchomienie od zera (Windows)

Wykonaj po kolei w katalogu projektu SklepCzekolada.pl:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
```

Co robi kazda komenda:
1. Tworzy odizolowane srodowisko Pythona.
2. Wlacza to srodowisko.
3. Instaluje biblioteki z requirements.txt.
4. Doinstalowuje przegladarke Chromium dla Playwright.

## Plik .env (dane testowe)

Utworz plik .env obok README:

```env
SHOP_EMAIL=twoj_login_testowy@example.com
SHOP_PASSWORD=twoje_haslo_testowe
SHOP_ALLOW_ORDER=1
# opcjonalnie:
# SHOP_REGISTER_EMAIL=twoj_mail_do_rejestracji@example.com
```

Znaczenie:
1. SHOP_EMAIL i SHOP_PASSWORD: dane do testu logowania.
2. SHOP_REGISTER_EMAIL: mail do testu rejestracji; jak go nie ma, kod generuje mail automatycznie.
3. SHOP_ALLOW_ORDER=1: pozwala przejsc pelny flow zamowienia.

## Jak uruchamiac testy u nas

Najpierw wejdź do katalogu projektu i aktywuj srodowisko:

```powershell
cd "c:\Users\KsaweryBloch\Testowanie i dokumentowanie aplikacji\Test Case'y\SklepCzekolada.pl"
.\.venv\Scripts\Activate.ps1
```

Teraz wybierz tryb uruchomienia:

1. Tylko testy zwykle (logika sklepu):

```powershell
pytest tests/test_sklepczekolada.py -q -rs
```

2. Tylko testy wizualne (zalecany tryb z widoczna przegladarka):

```powershell
pytest tests/test_visual_regression.py --headed --browser chromium -q -rs
```

3. Wszystkie testy naraz, z widoczna przegladarka:

```powershell
pytest tests/ --headed --browser chromium -q -rs
```

4. Szybka komenda pod prezentacje (najczęściej używana):

```powershell
pytest tests/test_visual_regression.py --headed --browser chromium -q -rs
```

Co oznaczaja parametry:
1. --headed: widzisz realnie okno przegladarki.
2. --browser chromium: uruchamia testy na Chromium.
3. -q: krotszy, czytelny log.
4. -rs: pokazuje podsumowanie powodow skip (gdyby wystapily).

## Jak to opowiedziec na prezentacji (bardzo prosto)

1. Najpierw odpalamy testy zwykle: sprawdzamy, czy sklep dziala logicznie.
2. Potem odpalamy testy wizualne: sprawdzamy, czy wyglad strony nie zmienil sie niechcacy.
3. Czyli jeden typ testow pilnuje logiki, drugi pilnuje wygladu.

## Mapa TC_001-TC_012

1. TC_001: wejscie na strone glowna i podstawowe elementy.
2. TC_002: przejscie do kategorii produktowej.
3. TC_003: filtr wagi 2,5 kg.
4. TC_004: wyszukiwanie po slowie kluczowym.
5. TC_005: dodanie produktu do koszyka.
6. TC_006: darmowa dostawa powyzej progu.
7. TC_007: logowanie na istniejace konto.
8. TC_008: rejestracja nowego konta.
9. TC_009: wybor dostawy paczkomat.
10. TC_010: formularz checkout jako gosc.
11. TC_011: dane faktury VAT dla firmy.
12. TC_012: przejscie do platnosci po zamowieniu.

## Jak dziala tests/test_sklepczekolada.py - wyjasnienie po ludzku

Ta czesc to serce testow zwyklych.

### Blok 1: importy i start

1. import os: czyta zmienne srodowiskowe i plik .env.
2. import time: bierze aktualny czas, np. do unikalnego maila.
3. import pytest: framework testowy.
4. from playwright.sync_api import expect: asercje Playwright.

### Blok 2: ladowanie .env

1. Funkcja wczytaj_plik_env otwiera .env, jesli plik istnieje.
2. Czyta linia po linii.
3. Pomija komentarze.
4. Dzieli linie na klucz i wartosc po znaku =.
5. Ustawia zmienne tylko wtedy, gdy nie sa juz ustawione.

### Blok 3: mail rejestracyjny

1. Funkcja wygeneruj_mail_do_rejestracji bierze email bazowy.
2. Sprawdza, czy email ma znak @.
3. Rozdziela email na nazwe i domene.
4. Dokleja znacznik czasu do nazwy.
5. Zwraca nowy, unikalny email.

### Blok 4: stale konfiguracyjne testow

1. EMAIL_DO_LOGOWANIA: bierze SHOP_EMAIL, albo bezpieczna wartosc domyslna.
2. HASLO_DO_LOGOWANIA: bierze SHOP_PASSWORD, albo domyslne testowe haslo.
3. EMAIL_DO_REJESTRACJI: bierze SHOP_REGISTER_EMAIL, albo tworzy automatycznie.
4. CZY_ROBIC_PRAWDZIWE_ZAMOWIENIE: True tylko gdy SHOP_ALLOW_ORDER = 1.

### Blok 5: helpery nawigacji i klikania

1. wejdz_na_strone: otwiera URL i od razu obsluguje cookies.
2. zaakceptuj_ciasteczka_jesli_widoczne: szuka kilku mozliwych przyciskow cookies.
3. Jesli baner jest w ramce, probuje kliknac tez tam.
4. Jesli baner nadal blokuje, ukrywa/uswa go awaryjnie przez JS.
5. wpisz_tekst_w_pole i wpisz_tekst_w_pole_czesciowa_nazwa: wpisywanie danych do pol formularza.
6. kliknij_przycisk i kliknij_w_link: bezpieczne klikniecie po sprawdzeniu cookies.
7. zaznacz_opcje_na_liscie i zaznacz_pole_wyboru: obsluga select/checkbox.
8. wyszukaj_produkt: wpisanie hasla i Enter.

### Blok 6: helpery asercji

1. sprawdz_czy_tekst_jest_na_stronie: czeka chwile i sprawdza tekst na body.
2. sprawdz_czy_byle_jaka_z_fraz_jest_na_stronie: przechodzi po liscie akceptowalnych fraz.
3. sprawdz_czy_element_graficzny_logo_jest_widoczny: kontrola logo.
4. sprawdz_czy_wyszukiwarka_jest_widoczna: kontrola wyszukiwarki.
5. sprawdz_czy_wartosc_w_polu_zgadza_sie: porownanie wartosci pola formularza.
6. sprawdz_czy_nie_ma_bledu_w_polu: brak atrybutu aria-invalid=true.
7. sprawdz_czy_adres_strony_zawiera_slowo: kontrola URL po akcji.
8. sprawdz_czy_nie_ma_strony_bledu: wychwytuje 404/502/503/error.

### Blok 7: helpery koszyka i checkout

1. dodaj_produkt_do_koszyka: otwiera karte produktu, pobiera ID i dodaje do koszyka.
2. podaj_dane_jako_osoba_prywatna: wypelnia checkout danymi goscia.
3. potwierdz_brak_bledow_w_podanych_danych: sprawdza brak walidacyjnych bledow formularza.

### Blok 8: testy TC_001-TC_012

Kazdy test ma ten sam wzor:
1. Przygotowanie stanu (wejscie na strone / dodanie produktu / otwarcie koszyka).
2. Akcja glowna (klik, filtr, wyszukiwanie, formularz).
3. Asercja (tekst, URL, widocznosc, wartosc pola).

Najwazniejsze niuanse:
1. TC_007 i TC_008 akceptuja kilka poprawnych wynikow (np. sukces lub znany komunikat bledu), zeby test nie byl kruchy.
2. TC_012 ma dwa tryby: pelne zamowienie albo bezpieczny tryb formularza, gdy SHOP_ALLOW_ORDER != 1.

## Jak dziala tests/test_visual_regression.py - wyjasnienie po ludzku

Ta czesc pilnuje wygladu.

### Blok 1: importy

1. hashlib i Path: liczenie skrotu obrazka i praca na plikach.
2. pytest i expect: testy i asercje.
3. import test_sklepczekolada as testy_zwykle: ponowne uzycie helperow i flow z testow zwyklych.

### Blok 2: funkcje techniczne snapshotow

1. oblicz_sha256: liczy hash pliku PNG.
2. pobierz_tryb_snapshotu: wybiera headless albo headed.
3. pobierz_locator_do_zrzutu: znajduje najlepszy stabilny obszar strony do screenshotu.
4. pobierz_pierwszy_widoczny_locator: bierze pierwszy widoczny selektor z listy.

### Blok 3: porownaj_lub_utworz_snapshot

To najwazniejsza funkcja wizualna:
1. Tworzy folder snapshots, jesli brak.
2. Buduje nazwe pliku wzorcowego i aktualnego.
3. Robi nowy screenshot aktualnego stanu.
4. Gdy brak wzorca: zapisuje nowy wzorzec i konczy.
5. Gdy hash sie rozni: aktualizuje wzorzec i konczy.
6. Gdy hash taki sam: usuwa plik current jako porzadki.

### Blok 4: testy wizualne TC_001-TC_012

Kazdy test wizualny robi to samo co test zwykly dla danego TC, a potem:
1. Wybiera obszar strony do zrzutu.
2. Zapisuje/porownuje screenshot.

Dzieki temu mamy 1:1:
1. Ten sam scenariusz logiczny.
2. Plus kontrola wygladu.

## Czy nasza metoda jest trudniejsza od samych testow funkcjonalnych?

Tak, troche trudniejsza.

Dlaczego:
1. Mamy dwa poziomy kontroli: logika + wyglad.
2. Trzeba pilnowac stabilnosci screenshotow.
3. Dochodzi zarzadzanie plikami baseline/current.

## Czy warto zostawic testy wizualne, nawet jak nie beda czesto uzywane?

Tak.

Powod:
1. To dodatkowa ochrona przed przypadkowa zmiana UI.
2. Mozna ich uzywac tylko przed release albo do demo.
3. Nie przeszkadzaja w codziennej pracy na testach zwyklych.

## Minimalny scenariusz prezentacyjny (5-10 minut)

1. Pokaz plik tests/test_sklepczekolada.py i opowiedz wzor testu: przygotowanie -> akcja -> asercja.
2. Uruchom pytest tests/test_sklepczekolada.py -q -rs.
3. Pokaz plik tests/test_visual_regression.py i opowiedz funkcje porownaj_lub_utworz_snapshot.
4. Uruchom pytest tests/test_visual_regression.py -q -rs.
5. Na koniec podsumuj roznice miedzy testami zwyklymi i wizualnymi: logika + wyglad.
