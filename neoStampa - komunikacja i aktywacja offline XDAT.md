# neoStampa Delta — pobranie XDAT i aktywacja offline

**Wniosek z zapisu z 19 grudnia 2026 r.** Serwer Inèdit zwrócił plik `newActivation.xdat` o rozmiarze 465 bajtów. W zapisie nie ma potwierdzenia, że aplikacja zaimportowała ten plik ani że zmienił się stan licencji. Cztery odpowiedzi `Accepted` dotyczą przyjęcia kolejek drukarek przez lokalny proces neoControl.

## Przebieg sesji

Numery odpowiadają kolejności wpisów w pliku HAR, licząc od 1. Godziny podano według zegara klienta (UTC+01:00).

| Wpis | Godzina | Operacja | Co wynika z odpowiedzi |
| --- | --- | --- | --- |
| 2 i 36 | 21:18:45 i 21:19:01 | neoControl, `jobStatus` | HTTP 200, ale XML zgłasza brak nazwy zadania lub pary identyfikatorów grupy i obiektu. |
| 4 | 21:18:49 | Otwarcie sesji w serwisie Inèdit | Strona informuje o oczekiwaniu na autoryzację. |
| 21 | 21:18:57 | Wybór pozycji z listy dongli | Strona pokazuje `NOT ACTIVE`, informację o wygaśnięciu wsparcia 10 miesięcy wcześniej i o możliwości dalszej pracy z wersją 26.3.1. |
| 35 | 21:18:59 | Pobranie załącznika | HTTP 200, typ `application/xdat`, nazwa `newActivation.xdat`, 465 B. |
| 37–40 | 21:19:19–20 | neoControl, `queueInit` | Przyjęto cztery kolejki drukarek. |

W odpowiedzi nr 21 element HTML `meta refresh` wskazywał adres pobrania z wpisu nr 35. Zapis nie potwierdza kliknięcia przycisku „Continue without support”. Wygaśnięcie wsparcia i stan aktywacji są na stronie opisane oddzielnie.

Wszystkie 41 wpisów obejmują 3 operacje serwisu aktywacyjnego, 6 lokalnych wywołań neoControl, 6 tuneli HTTPS, 24 pobrania zasobów strony i 2 inne wymiany. Kod 408 dotyczył telemetrii Microsoft.

## Lokalny serwer pliku

Serwer testowy w Pythonie udostępniał jeden plik przez HTTP na interfejsie lokalnym. Testy na sztucznym pliku sprawdziły zgodność bajtów, nagłówki, reakcję na zmianę i brak pliku oraz odmowę dostępu do innych ścieżek. Nie przeprowadzono testu aktywacji w neoStampa.

W zarejestrowanej sesji neoStampa korzystała z HTTPS i sesji WebObjects w domenie `nam.inedit.com`. Lokalna usługa neoControl obsługiwała zadania i kolejki drukarek. W sprawdzonej dokumentacji producenta nie znaleziono ustawienia własnego adresu serwera aktywacji.

## Jak wczytać posiadany plik XDAT

1. Podłącz właściwy dongle. Uruchom neoStampa z wciśniętym klawiszem **Shift** aż do wyświetlenia okna aktywacji. W działającym programie wybierz **Help → Activation Keys**.
2. Jeśli program wykrył kilka kluczy, wybierz ten, dla którego wydano plik. Kliknij ikonę folderu i wskaż plik XDAT.
3. Kliknij **Apply**. Sprawdź stan licencji i listę modułów neoStampa w **Info**, a następnie zatwierdź przyciskiem **OK**.

Producent wymienia poprawkę ręcznego dodawania plików XDAT w wersji 26.9. Sam zapis HAR nie pozwala ustalić, czy ten błąd wystąpił podczas analizowanej sesji.

## Źródła i zakres

- Lokalny zapis HAR z 19.12.2026 oraz testy serwera z 20.12.2026. Pominięto zawartość licencji, dane sesji, identyfikatory urządzeń i surowy ruch sieciowy.
- [Inèdit — instrukcja aktywacji offline z pliku XDAT](https://inedit.freshdesk.com/en/support/solutions/articles/14000130554-how-to-apply-xdat-offline-application-license-activation)
- [Inèdit — zmiany w neoStampa 26, sekcja 26.9](https://inedit.freshdesk.com/en/support/solutions/articles/14000162742-release-notes-ns-v26)
