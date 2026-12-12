# Stampa (NeoStampa RIP) — Podsumowanie etapu 1: architektura licencji i mechanizm walidacji

Data: 2026-12-12
Narzędzia: Ghidra (MCP), analiza statyczna cpfwk80.dll / cprip80.dll
Cel: rozumienie walidacji dongla/użytkownika, serwery, fundament pod generator licencji

---

## 1. Architektura — 3 warstwy

| Moduł | Rola |
|---|---|
| **cpfwk80.dll** | Framework aplikacji: `CCPrintApp::initProteccio`, bramka `doVerificarProteccio` |
| **cprip80.dll** | **`CLlicenciaRipNeo`** — klasa licencji NeoStampa (pełna implementacja) |
| **gsfwk63.dll** | Klasa bazowa `CLlicencia` + `CFitxerLIC` + `TProteccio` (legacy/klasyczny LIC) |
| **neoKey.dll** | **Rdzeń walidacji** — własne API Inedit na bazie dongla Rockey (Feitian) |

---

## 2. Łańcuch inicjalizacji (cpfwk80.dll)

`CCPrintApp::initProteccio` (0x18000a640):
1. Czyta konfigurację OEM (`[App]`): **`LicFile`** (nazwa pliku licencji, domyślnie `xdat`), `NeoProduct` (int), `NeoVendor` (int), `DefaultDrv`, **`WebActivation`** (yes/true/on/enabled/1/Y)
2. Ścieżka = `GetRutaDades() + LicFile` (np. ...\<dane>\xdat\<nazwa>)
3. Tworzy `CLlicenciaRipNeo` (0x108 B) — obiekt w `CCPrintApp+0x730`, wywołuje `Init(..., tryb)`, `AddForbiddenOption(0x74)`
4. **Szyferek debug: F10+F11** (`AfxTestTecla(0xa0)&&AfxTestTecla(0xa1)`) → `Init(..., 0)` zamiast 1
5. `TInformacioPrograma::SetModeLlicencia(objekt+0x18)` — tryb licencji

**Bramka przed drukiem** — `CCPrintDoc::doVerificarProteccio` (0x18000f500, wywoływana z `doImprimir` i hot folder):
- `EsDemo()` → tryb demo
- inaczej `TestOpcio(0x0e)` i `TestOpcio(0x0f)` — opcje muszą być aktywne
- wynik (0=ok / 1=demo / 2=SEP) do `TConfigDriverRip+0xb8`
- komunikat: „unable to verify software protection ... DEMO mode (50 node max)"

---

## 3. Układ obiektu CLlicenciaRipNeo (cprip80.dll)

Konstruktor: `CLlicenciaRipNeo(neoProduct, neoVendor, 0x1a, 3, licFile, defaultDrv, webFlag, ...)`

| Offset | Znaczenie |
|---|---|
| `+0x0f` | param1 (0x1a=26, prawdopodobnie typ/flagi) |
| `+0x10` | NeoProduct |
| `+0x11` (0x88) | **ścieżka pliku licencji (XDAT)** |
| `+0x12` (0x90) | nazwa licencji |
| `+0x13` (0x94) | webFlag (WebActivation) |
| `+0x14` (0x98) | nazwa hosta (do `InternetCheckConnectionW`) |
| `+0x15` (0x9c) | flaga signature-check |
| `+0x18` | **tryb licencji: 0=brak, 1=aktywna, 2=demo** |
| `+0x20` (0xa0) | nazwa aplikacji |
| `+0x21` (0xa4) | handle produktu po logowaniu |
| `+0x22` (0xa8) | lista opcji (CRegLicOpcio), licznik w `+0xd4` |
| `+0x30` (0x180) | bitmaska statusów (bit1 = xarxa/test sieci) |
| `+0x78` (0x3c0) | **NeoVendor (productID2)** |
| `+0x7c` (0x3e0) | **NeoProduct (productID1)** |
| `+0x108` | handle produktu neoKey |
| `+0x110` | **handle keychain neoKey** |

## 4. Rdzeń walidacji — API neoKey.dll

Łańcuch z `Test` / `doRefreshActivation` (cprip80.dll):
```
neoKey_LogrunProduct(hdl, productID, vendorID, 0)      // czy jest aktywacja do odnowienia
neoKey_CreateKeychain(mask, std::string, ptr, 0)       // otwiera dongle (Rockey2/4ND)
neoKey_LoadRegisterFile(scieżka XDAT)                   // loaduje plik rejestracji
neoKey_VerifyProductByRegisterWithOptions(keychain, reg, productID, vendorID)
neoKey_LoginProductByRegister(keychain, reg, productID, vendorID)  // sukces → tryb=1
neoKey_CloseRegister / neoKey_DeleteKeychain / neoKey_Free
neoKey_GetKeyByIndex / neoKey_KeyInformation           // odczyt kluczy (UUID, serial...)
neoKey_RegisterActivation / neoKey_RegisterActivationByXDat  // ZAPIS aktywacji
neoKey_LogrunProduct                                   // retry pętla z paskiem postępu
```
Wniosek: **plik XDAT = plik rejestracji**, a `neoKey_VerifyProductByRegisterWithOptions` porównuje jego zawartość z zawartością dongla. To jest punkt, który trzeba odtworzyć w generatorze.

## 5. Aktywacja web (odpowiedź na pytanie o serwer)

`doInitActivation` (0x1800d2750):
- `InternetCheckConnectionW(host, 1, 0)` — sprawdzane przed aktywacją
- `buildActivationURL` (0x1800d2230): `neoUT_CreateDictionary` + `_fillTokenData` → **`neoUT_EncodeToken`** → token; URL = `<base> + "?token=" + token + "&language=" + lang` (neoUtilities.dll = `neoUT_*`)
- baza URL w stringach: **`.../cgi-bin/WebObjects/nam.woa/wa/wl`** (web-owa Neo) + `&asJSON=true`
- `doShowWebActivation` → okno rejestracji (firma/e-mail/kod weryfikacyjny)
- `doRefreshActivation` (0x1800d3240) — odświeża przy starcie: **jeśli dongle+XDAT OK, nie łączy się z siecią**

**`onTestXarxa`** (0x1800d4d90) — tryb 1: wraca bit1 z `+0x30`; tryb 2 (demo): wraca 1. Test sieci dotyczy trybu DEMO/xarxa, nie licencji z dongla.

### `_fillTokenData` (0x1800d1980) — dane wysyłane do serwera aktywacji
Słownik: **product (NeoProduct), vendor (NeoVendor), 0x1a, 10, nazwa modułu (AfxGetModuleState+0x20), wersja, produkt-36, tytuł aplikacji, UUID dongla, Fingerprint dongla, typ dongla (Rockey4ND/Rockey2), serial (R2), data, status (v/p/y/m/e/dark/h), cl/active, `{"k":"v",}`, errorType, wr, of, EraseUnaVez**
→ serwer widzi: id produktu, id vendora, **UUID i serial dongla, fingerprint komputera, wersję**

## 6. Klucze dongla — `neoKey_KeyInformation` (typy)

Stringi w cprip80.dll: `lic2`, **`UUID`**, `Fingerprint`, `Rockey4ND`, `Rockey2`, `R2`, oraz typy informacji: `v`, `p`, `y`, `m`, `e`, `dark`, `h`, `YES`, `cl`, `a`, `n`, `u`, `d`, `s`, `l`, `errorType`

→ klucze w donglu to pary typ/wartość; UUID i Fingerprint są kluczowe dla aktywacji (bind dongla do konta).

## 7. `doUpdateOptions` (0x1800d38b0) — MAPA OPCJI LICENCJI (do generatora!)

Parsuje string z odpowiedzi/licencji (`wcstok` po `;`) i tworzy `CRegLicOpcio` o id:

| Token | ID opcji | Prawdopodobna funkcja |
|---|---|---|
| `PS` | **3** | PostScript |
| `H` | (niezn.) | |
| `R` | (niezn.) | |
| `SIM` | **0x65=101** | Symulacja |
| `HF` | **0x66=102** | High Frequency |
| `T` | **4** | |
| `F` | (niezn.) | |
| `NC` | **0x6b=107** | |
| `FO` | **0x68=104** | |
| `ICC` | **0x67=103** | Profile ICC |
| `CMYKICC` | **0x6c=108** | CMYK ICC |
| `NPS` | **0x6e=110** | |
| `NOLYT` | **0x6d=109** | |
| `NOPRT` | **0x72=114** | No Print |
| `V` | **0x7a=122** | |
| `DTGO` | **0x6f=111** | DTG |
| `DL` | **0x74=116** | |
| `CA` | **0x75=117** | |
| `CRO` | **0x71=113** | Crop |
| `DRD` | **0x76=118** | |
| `0x77`..`0x7d` | 119-125 | pozostałe (w tym `0x74`=forbidden z initProteccio, `0x7d`=apex level) |

**Bramka druku = opcje 0x0e(14) i 0x0f(15)** — id z innego zakresu (testowane w doVerificarProteccio), tworzone przez `Init` z odpowiedzi `doInitActivation` (insert `FUN_1800d1570(0x0e/0x0f)`).

## 8. `TestOpcio` (0x1800d1500)

`TestOpcioBool` (gsfwk63) → `TestOpcio` (gsfwk63) — przeszukuje listę `CRegLicOpcio` z obiektu (+0x22) po id i wraca wartość. To jedyne API, którego potrzebuje reszta aplikacji.

---

## 9. Odpowiedzi na pytania projektowe

1. **Jak przebiega walidacja?** Plik XDAT (rejestracja) + dongle Rockey (Feitian, komunikacja HID `HidD_Set/GetFeature`): `LoadRegisterFile` → `VerifyProductByRegisterWithOptions` → `LoginProductByRegister` → tryb=1. Opcje (DTG, ICC, CRO...) rozkładane z zawartości licencji przez `doUpdateOptions`.
2. **Z jakim serwerem się łączy?** Tylko **przy aktywacji/refresh**: WebObjects **`nam.woa`** (`/cgi-bin/WebObjects/nam.woa/wa/wl?token=...`), adres hosta z obiektu `+0x14`. Działa tylko jeśli `WebActivation` włączone.
3. **Czy połączenie aktywne przez całą sesję?** **NIE** — przy ważnej licencji z donglem aplikacja nie utrzymuje połączenia (doRefreshActivation kończy się po walidacji). Połączenie żywe w tle = tylko lokalny HTTP `http://127.0.0.1:<port>/` (kolejka/neowebbrowser). `onTestXarxa` dotyczy demo.
4. **Szyferek:** F10+F11 przy starcie → `Init(...,0)`.
5. **Tryb demo** (tryb=2): druk dozwolony z limitami („50 node max"), test xarxa=1.

## 10. Plan generatora licencji (wstępny)

Kolejne etapy:
1. **neoKey.dll** — dekompiłacja `neoKey_VerifyProductByRegisterWithOptions`, `neoKey_LoginProductByRegister`, `neoKey_RegisterActivationByXDat`: format pliku XDAT, checksum, polary (UUID, Fingerprint, data ważności, opcje, drukarki)
2. **Rockey2.dll / dpwin64.dll** — protokół dongla (VID 0x096E, Feitian, HID 19/25-byte packets, checksum XOR — część już znana z poprzedniej analizy neoKey.dll: `0x180002cc0` transakcja, `0x180004530` send_command)
3. **gsfwk63.dll** — `CFitxerLIC`/`TProteccio` (starszy format .LIC, ewentualnie druga droga walidacji)
4. Zbudować XDAT: opcje (lista z pkt 7), data ważności, UUID, drukarki → przetestować `Apply` w Help→Activation keys
5. Opcjonalnie: patch `doVerificarProteccio` / `TestOpcio` jako fallback

## Stan i TODO

- [x] cpfwk80.dll: łańcuch initProteccio, doVerificarProteccio, szyferek F10+F11
- [x] cprip80.dll: CLlicenciaRipNeo (Init/Test/TestOpcio/onTestXarxa/InitNucleus/doInitActivation/doRefreshActivation/buildActivationURL/_fillTokenData/doUpdateOptions), układ obiektu, API neoKey, mapa opcji
- [ ] neoKey.dll: format XDAT + walidacja (KOLEJNY KROK)
- [ ] gsfwk63.dll: CFitxerLIC/TProteccio
- [ ] Dynamicznie: potwierdzenie adresu hosta (zmienne OEM), test F10+F11, zrzut XDAT z dongla
