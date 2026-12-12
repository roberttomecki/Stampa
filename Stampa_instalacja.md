# NeoStampa: pobranie, instalacja i rejestracja

Stan na: 12.12.2026

Instrukcja w punktach na podstawie 34 filmów z playlisty „Neostampa” kanału DTF Station. Cały proces to: klucz USB, pobranie z Quick Start Guide, instalacja, rejestracja klucza przy pierwszym uruchomieniu, sterownik drukarki i import profili.

## Zanim zaczniesz

- **Znajdź klucz USB (dongle).** Jest w żółtej torebce z napisem „Important”, zwykle w paczce z materiałami eksploatacyjnymi albo w kartonie drukarki. Nie wyrzucaj jej: bez klucza NeoStampa się nie uruchomi i nie wydrukuje, a zgubiony klucz trzeba odkupić.
- **Numer seryjny** potrzebny przy rejestracji jest nadrukowany na samym kluczu.
- **Quick Start Guide (PDF)** dla Twojej drukarki. Jeśli go nie masz, poproś dealera albo pobierz go z kanału resources na Discordzie DTF Station.
- **Discord DTF Station:** w kanale „resources” jest link do folderu Google Drive z zawartością pendrive’ów do wszystkich urządzeń (NeoStampa, profile, DigiRIP, Pilot, instrukcje). Warto go dodać do ulubionych.
- Na komputerze powinno już działać oprogramowanie sterujące drukarką (DTF Station Pilot albo Hosonsoft), bo NeoStampa wysyła do niego zadania.

## Pobranie i instalacja

1. Otwórz Quick Start Guide PDF (otworzy się w przeglądarce) i kliknij sekcję **Important Resources** (kod QR lub link).
2. Wejdź do folderu **Neostampa**, a w nim do folderu swojej drukarki (w filmie: Prestige R2 Pro).
3. Pobierz instalator NeoStampa RIP: **Download**, potem **Download anyway**. Numer wersji zmienia się co miesiąc (w filmach 25.2, 25.5, 25.6), bierz najnowszą z folderu.
4. Uruchom pobrany plik dwuklikiem i potwierdź okno uprawnień Windows.
5. Wybierz język, **OK**, zaakceptuj licencję, **Next**, **Next**, **Install**. Instalacja trwa do około 10 minut.
6. Kliknij **Finish**.
7. Uruchom program: menu Start, wpisz „Neostampa” (skrót nazywa się **NeoStampa Delta**). Warto przypiąć go do paska zadań.

## Rejestracja i aktywacja klucza

Rejestracja odbywa się przy pierwszym uruchomieniu programu z włożonym kluczem. Licencja jest w kluczu (XDAT), nie ma osobnego kodu aktywacyjnego.

1. Włóż klucz USB i zaczekaj, aż jego dioda zapali się na zielono.
2. Uruchom **NeoStampa Delta** i na wszystkie pytania odpowiadaj **Yes**. Pierwsze uruchomienie może chwilę potrwać, bo w tle instaluje się obsługa klucza.
3. W oknie rejestracji wpisz dane konta (firma, e-mail itd.) i kliknij **Continue**.
4. Sprawdź skrzynkę: przyjdzie kod weryfikacyjny od neostampa lub inedit.com. Wpisz go i kliknij **Continue**.
5. Wpisz dane drukarki i ewentualnie kolejne drukarki (w filmie: Prestige R2 Pro i Prestige XL2).
6. Kliknij **Request trial**, potem **Continue trial** i **OK**. Komunikat powinien potwierdzić aktywację oprogramowania (w filmie widać okres 1 miesiąca, ale u Ciebie ma być informacja o udanej aktywacji).
7. Sprawdź licencję: **Help → Activation keys** ma pokazywać ważną licencję. Przycisk **Info** po wybraniu klucza pokazuje, że jest aktywny, oraz jego datę ważności.

Jeśli klucz się nie zarejestruje: odłącz wszystkie urządzenia USB oprócz klucza, zrestartuj komputer i uruchom NeoStampa ponownie. Gdy to nie pomoże, zgłoś się na Discordzie DTF Station.

## Sterownik drukarki i profile

**Sterownik** (okno Printer Configuration pojawia się zaraz po aktywacji; później: Printer settings):

1. Kliknij **Add**, wybierz **DTF Station**, potem swój model drukarki i **Install**, **OK**.
2. Wybierz połączenie:
   - **TCP/IP**: zadanie z NeoStampa trafia od razu do Pilota i drukarka zaczyna drukować (zalecane).
   - **File**: zadanie zapisuje się jako plik PRT, który otwierasz w Pilocie osobno.
3. Kliknij **Close**.

**Profile drukarki (schematy ICC):**

1. W Quick Start Guide otwórz Important Resources → Neostampa → folder drukarki.
2. Pobierz paczkę dla każdego trybu, którego używasz (dla R2 Pro: 720×1800 jako standard, opcjonalnie 720×2400 i 1200).
3. Rozpakuj każdą paczkę (**Extract all**) i trzymaj folder w stałym miejscu, np. na pulpicie. Usunięcie rozpakowanych plików psuje profile.
4. W NeoStampa: **New job**, typ dokumentu **DTG/DTF**, wybierz drukarkę, **OK**.
5. Kliknij ikonę **trzech kropek** (menedżer schematów), **Add**, wejdź do rozpakowanego folderu i podfolderu, wybierz plik **.CPS**.
6. Ustaw właściwy tryb (np. 5 kolorów) i jakość (np. 720×1800), liczbę przejść pomiń.
7. W podglądzie kolorów trybu zmień kolor **pomarańczowy na biały**, **OK**, **Save**, **Yes**.
8. Powtórz dla kolejnych trybów. Gdy pojawi się błąd „printing mode not supported”, popraw tryb i jakość zgodnie z instrukcją z filmu.
9. Kontrola kolejności tuszy: w menedżerze schematów **trzy kropki → Edit → Print** drukuje wzornik kolorów z numerami. Zdjęcie wydruku i zrzut ekranu tej strony wyślij technikowi. Jeśli kolejność się nie zgadza, zamień kolory w ustawieniach (np. zielony z czerwonym), **OK**, **Save**, **Yes**.

## Pierwsza konfiguracja

1. **New job**, wybierz drukarkę i schemat, **OK**.
2. W Predefined sizes ustaw szerokość folii (np. 13 cali; prawy klik na polu zmienia jednostki na mm lub cm). Długości i marginesów nie zaznaczaj.
3. **New**, nazwij profil mediów i zmień kolor medium na szary (RGB 105), żeby białe tło grafik było widoczne. Dla innych szerokości dodaj kolejne profile.
4. Otwórz **Control Center** (ikona). W **Preferences** ustaw walutę i jednostki, w **Services** kliknij **Check status** przy obu usługach.
5. W **Data sources** dodaj adres **127.0.0.1**, jeśli go nie ma. Bez tego historia i koszty zadań nie będą zapisywane.
6. W **Consumables** wpisz koszt folii (szerokość, długość rolki, cena), a po pierwszym wydruku ceny tuszy (**Add price**).
7. Wydruk testowy: **Add file**, **Nest** (odstęp 0,25 cala), **Print** przy połączeniu TCP/IP.

## Aktualizacje i licencje próbne

- **Sprawdzenie wersji:** w nazwie NeoStampa Delta albo **Help → About NeoStampa**.
- **Aktualizacja:** pobierz nowszy instalator z tego samego folderu i uruchom go na istniejącej instalacji (język, licencja, Next, Install). Najpierw całkowicie zamknij NeoStampa, inaczej pojawi się błąd zastępowania plików. Po instalacji uruchom program i sprawdź komunikat „License validated”.
- Producent wydaje aktualizacje co miesiąc, nie wszystkie dotyczą DTF. Wersja 25.4 miała problem z white choke, zalecane jest co najmniej 25.5.
- **Ręczna aktualizacja licencji (plik XDAT):** Help → Activation keys, Explore, wybierz najnowszy przesłany plik (np. z końcówką -3), Apply, OK.
- **Wersje próbne dla zespołu:** jedna licencja próbna na jeden komputer i jeden e-mail. Do zgłoszenia potrzebny jest UUID komputera (widoczny w oknie rejestracji) i firmowy adres e-mail.
- Gdy licencja próbna wygasa, można raz poprosić o przedłużenie (np. o 15 lub 30 dni).

## Najczęstsze problemy

| Objaw | Rozwiązanie |
| --- | --- |
| Klucz nie jest rozpoznawany przy rejestracji | Odłącz inne USB, zostaw tylko klucz, zrestartuj komputer, uruchom NeoStampa ponownie. |
| „Error 5 opening device”, zadanie nie pojawia się w kolejce Pilota | Usługa NWReceive nie działa. Uruchom C:\\DTF Station Pilot\\NWReceive.exe (lub w folderze Hosonsoft) i sprawdź w Menedżerze zadań. |
| Błąd 21106 / 011066 „failed to obtain horizontal print resolution” (R2 Pro) | W Pilocie: Advanced → Print configuration, dla 720×2400 zmień 8 pass na 16 pass, Save. |
| Serwer NeoStampa lub kalkulacja kosztów nie działa, potrzebny reset ustawień | Reset folderu publicznego: zakończ procesy Non-Sucking Service Manager, Java i Control Center, dodaj wyjątki Windows Security dla C:\\inetpub, C:\\Program Files\\Inedit i C:\\Users\\Public\\Documents\\NeoStampa 10, przemianuj folder NeoStampa 10 na „…bak”, uruchom program i od razu przenieś zachowany plik do nowego folderu. Usuwa to własne tryby i koszty. |

## Źródła

Przejrzane wszystkie 34 filmy [playlisty](https://www.youtube.com/playlist?list=PLvx4AE3teWByIye_yqJ06fe1d77UgfFb_) (transkrypcje). Instrukcja opiera się głównie na tych:

- [Must Watch: Look for your Neostampa Software USB Dongle](https://www.youtube.com/watch?v=E-biLPOubdo)
- [How to Download and Install Neostampa RIP Software Using Your Quick Start Guide](https://www.youtube.com/watch?v=ICPcUMsm9jc)
- [Activating the Neostampa Dongle and Installing the Printer Driver Properly (xdat)](https://www.youtube.com/watch?v=Eqf5PckmRTc)
- [How to Download and Install Neostampa Printer Scheme (ICC Profile)](https://www.youtube.com/watch?v=M0HaqMIV9UY)
- [How to Install Printer Driver and Understand TCPIP and File Output Type](https://www.youtube.com/watch?v=C1WsuB_UGNM)
- [How to Setup Media and Control Center for Cost Calculation](https://www.youtube.com/watch?v=Ea345vrwQxk)
- [Neostampa Advanced Operation Tutorial](https://www.youtube.com/watch?v=NTu4wsi-UqM) (aktualizacje, licencje próbne, XDAT)
- [How to Print Custom Ink Setup Chart and Change the Ink Order](https://www.youtube.com/watch?v=4o7ifndNzCQ)
- [Digirip/Neostampa Connection Errors](https://www.youtube.com/watch?v=c72tK7mqU78), [Resolve 011066 Error](https://www.youtube.com/watch?v=0_uM24Kg4OQ), [Reset the Public Folder](https://www.youtube.com/watch?v=U30FQ7kVAE8)

Pozostałe 23 filmy dotyczą codziennej pracy (kolory, white choke, hot folder, print & cut, przegląd menu) i nie wnoszą nic do instalacji ani rejestracji.
