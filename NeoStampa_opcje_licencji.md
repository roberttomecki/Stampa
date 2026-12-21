# NeoStampa — opcje licencji, struktura klucza i kody produktów

Wynik analizy reverse-engineering (Ghidra) plików `cprip80.dll`, `cpfwk80.dll`, `gsfwk63.dll`, `neoKey.dll` oraz dekodowania realnego kodu aktywacji. NeoStampa / neoStampa Delta — Inèdit Software.

---

## 1. Numery opcji TestOpcio (cprip80.dll, zakres RIP 0x65–0x7D)

Funkcja `CLlicenciaRipNeo::TestOpcio(int opcja, CRegLicOpcio**)` @ `0x1800D1500` (slot vtable **+0xB0**). Nazwy z `GetNomOpcio` (`0x1800CF560`), etykiety licencji z `GetLicenseFeatures` (`0x1800D05D0`).

| Nr (hex) | Nr (dec) | Nazwa wewnętrzna (GetNomOpcio) | Etykieta w licencji (GetLicenseFeatures) | Uwagi |
|---|---|---|---|---|
| 0x65 | 101 | Hueman | Hueman | flaga funkcji |
| 0x66 | 102 | Rapport | Rapport | flaga funkcji |
| 0x67 | 103 | Separations | Separations | (0x6E/110 = ta sama nazwa) |
| 0x68 | 104 | Cut | Cut | flaga funkcji |
| 0x69 | 105 | DB | — | typ wartości 4 (nie bool) |
| 0x6A | 106 | D | DriverRIP | flaga funkcji |
| 0x6B | 107 | XJB | RIP Engine | flaga funkcji |
| 0x6C | 108 | neoControl | NeoControl | flaga funkcji |
| 0x6D | 109 | ICC Profiling | ICC Profiling | flaga funkcji |
| 0x6E | 110 | Separations | — | alias 0x67 |
| 0x6F | 111 | Print Server | — | |
| 0x71 | 113 | Color Variations | — | |
| 0x72 | 114 | CMYK ICC Profiling | — | |
| 0x73 | 115 | Simulator | — | |
| 0x74 | 116 | Layout disabled | — | flaga blokady |
| 0x75 | 117 | Printing disabled | — | flaga blokady |
| 0x76 | 118 | DTG | DTG | (0x78/120 = ta sama nazwa) |
| 0x77 | 119 | DeviceLink | DeviceLink | flaga funkcji |
| 0x78 | 120 | DTG | — | alias 0x76 |
| 0x79 | 121 | Live Canvas | Camera Assistant | flaga funkcji |
| 0x7A | 122 | DD | — | typ wartości 4 (nie bool) |
| 0x7B | 123 | Crypted jobs only | — | |
| 0x7C | 124 | Drop calibration | — | |
| 0x7D | 125 | GPU | GPU | typ wartości 6 |

Uwagi: 0x70 (112) nie występuje. Nazwy 0x65–0x68 pochodzą z zasobów stringów (`AfxLoadString` 0x5D87–0x5D8A). Numery poniżej 0x65 obsługuje klasa bazowa `CLlicencia` (nie zdefiniowane statycznie w cprip80).

---

## 2. Mechanizm TestOpcio i struktura `CRegLicOpcio` (gsfwk63.dll)

Silnik bazowy `CLlicencia` w **gsfwk63.dll**: `TestOpcio` @ `0x1800B9BA0`, `TestOpcioBool` `0x1800B9CC0`, `TestOpcioInt` `0x1800B9D30`, `TestOpcioReal` `0x1800B9DA0`, `TestOpcioString` `0x1800B9E00`, `GetValorOpcio` `0x1800BA300`.

`TestOpcio(numer)` przechodzi liniowo po **liście rekordów** pod `this+0x48` (liczba @ `+0x10`, tablica wskaźników @ `+0x8`) i szuka rekordu, w którym pole **`+0x28` == numer opcji**. Brak dopasowania → `AfxEsDemo()` (tryb demo). **Nie ma bitowego „segmentu" opcji na tym poziomie — opcje to rekordy.**

Struktura rekordu `CRegLicOpcio`:

| Offset | Pole | Znaczenie |
|---|---|---|
| +0x18 | flaga wygaśnięcia | ≠0 → opcja z limitem czasu |
| +0x1C | max dni | okno ważności |
| +0x28 | **numer opcji** | identyfikator (= numer TestOpcio) |
| +0x2C | długość wartości | liczba bajtów w +0x30 |
| +0x30 | wartość | bool / liczba / tekst |

Typ wartości (`GetTipusValorOpcio`, slot vtable +0xD8): **1=bool, 2=word(16b), 3=float, 4/5=string, 6=byte**.

Rekordy buduje `neoKey.dll` z dongla/kodu aktywacji (konstruktor `CRegLicOpcio`).

---

## 3. Struktura kodu aktywacji (segmenty seg0–seg4)

Wg dekodera `stampa_license_generator_v9.py`:

| Segment | Zawartość |
|---|---|
| seg0 | nagłówek: magic (seg0[0]), keyType (seg0[2]), bajty dongla (seg0[3:7]), suma kontrolna |
| seg1 | **opcje** — pary (indeks, maska 5-bit) = bitmapa NBitEncoder (160 bitów) |
| seg2 | **produkt**: product_id = seg2[0], typ (3/5/9), wygaśnięcie/daty |
| seg3 | data produktu (YY-MM-DD) |
| **seg4** | **lista tokenów opcji** (flagi licencji) + `_DATE:<epoch_ms>` |

---

## 4. seg4 — tokeny opcji (dekodowany realny klucz W1)

Rozkład klucza W1 (= oryginalny `inedit.xdat`): product_id=1, typ 9, wygaśnięcie **2026-03-04**, SetDate 2024-11-01, data 2025-03-04; bajty dongla [7,4,30,13] → 4 znaki **`74YD`**; seg1 = grupa 5 / maska 8 → **bit 28**.

seg4 (czysta treść): `D:DTF_STATION*;DB:DTF_STATION*;DTGO;H;HF;M:1;PS;XJB;_DATE:1741078480725`

| Token | Znaczenie | Powiązanie |
|---|---|---|
| `D:DTF_STATION*` | sterownik = DTF Station (wszystkie modele) | **D** = DriverRIP (0x6A), wartość = nazwa sterownika |
| `DB:DTF_STATION*` | sterownik Beta = DTF Station | **DB** (0x69) → dodatek NS8XAB |
| `DTGO` | tryb DTG Only | dodatek „Add DTG Only Option" |
| `H` | Hueman | opcja 0x65 |
| `HF` | filtr sterownika | → dodatek NS8XAC |
| `M:1` | tryb/wartość = 1 | opcja wartościowa |
| `PS` | Print Server | opcja 0x6F |
| `XJB` | silnik RIP | opcja 0x6B (RIP Engine) |

`_DATE:1741078480725` = epoka ms → 2025-03-04 (data aktywacji).

---

## 5. Kody produktów NS8* (SKU Inèdit)

Kody produktów **nie są** zapisane w binarce ani w segmentach klucza (klucz niesie tylko numeryczny `product_id`). Pojawiają się wyłącznie w atrybutach `Product`/`ProductDescription` pliku `inedit.xdat`, wpisanych przez aktywację vendora. Program sprawdza uprawnienia po numerze produktu + bitach/tokenach opcji; `neoKey_LoginProductNameByActivation` porównuje nazwę produktu z keychainem.

| Kod | Opis (z ProductDescription) |
|---|---|
| NS8B | neoStampa 8 Basic — produkt bazowy |
| NS8XAB | Addional Driver Beta for NS8 — dodatek (sterownik) |
| NS8XAC | Add Driver Filter for NS8 — dodatek (filtr sterownika) |
| NS8XAB | Add DTG Only Option — dodatek DTG |

Schemat (wnioskowany): **NS8** = neoStampa 8, **B** = Basic, **X** = eXtra/dodatek, **AB/AC** = konkretny moduł.

---

*Dokument wygenerowany z analizy RE. Pełna semantyka tokenów `HF` i `M:1` jest wnioskowana; pozostałe pola potwierdzone nazwami z binarek i dekodowaniem klucza.*
