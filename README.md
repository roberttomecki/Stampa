# Stampa / neoStampa — generator licencji `.xdat` (`v9.3`)

Narzędzie CLI w Pythonie 3 (bez zewnętrznych zależności) do generowania, dekodowania, weryfikacji offline oraz bezpiecznej instalacji plików licencyjnych `inedit.xdat` dla neoStampa (bez fizycznego klucza USB).

## Wymagania
- Python 3.8+ (standardowa biblioteka, zero zależności zewnętrznych)
- Identyfikator docelowej maszyny:
  - **Fingerprint** z okna aplikacji *Activation results → Found dongles* (np. `Yc92sWisgC`), **lub**
  - **UUID płyty głównej**: `(Get-CimInstance Win32_ComputerSystemProduct).UUID`

---

## 1. Test środowiska (offline, zero ryzyka)

Sprawdza wszystkie 8 bramek (`T1`–`T8`): roundtrip, sumę kontrolną, wyliczanie `PersonalCode`, maskę keychainu `0x41E`, schematy XML oraz zachowanie `mtime` przy backupie.

```powershell
python stampa_license_generator_v9_3.py --offline-test
```

Oczekiwany wynik: `8/8 ZALICZONA`.

---

## 2. Generowanie działającego pliku `.xdat`

### Wariant podstawowy (zalecany — sprawdzony na neoStampa Delta)
Używa `--product-id 1`, dat z działającego szablonu (`24-11-01` / `25-03-04`), pełnego zestawu opcji (`--options all`) oraz listy produktów w XML:

```powershell
python stampa_license_generator_v9_3.py `
  --uuid `
  --from-fingerprint Yc92sWisgC `
  --product-id 1 `
  --product-date 24-11-01 `
  --activation 25-03-04 `
  --expiration 31-12-31 `
  --options all `
  --product "NS8B;NS8XAB;NS8XAC;NS8XAB" `
  -o inedit_v9.xdat
```

### Wariant z własnym limitem drukarek / flagami `seg4`
Pole `--personal-code` odpowiada za segment `seg4` (m.in. limit maszyn `M:` i filtry sterowników `D:` / `DB:`):

```powershell
python stampa_license_generator_v9_3.py `
  --uuid `
  --from-fingerprint Yc92sWisgC `
  --product-id 1 `
  --product-date 24-11-01 `
  --activation 25-03-04 `
  --expiration 31-12-31 `
  --options all `
  --product "NS8B;NS8XAB;NS8XAC;NS8XAB" `
  --personal-code "D:DTF_STATION*;DB:DTF_STATION*;DTGO;H;HF;M:5;PS;XJB;_DATE:1741078480725" `
  -o inedit_v9.xdat
```

### Wariant z UUID płyty głównej (zamiast Fingerprinta)
```powershell
$uuid = (Get-CimInstance Win32_ComputerSystemProduct).UUID
python stampa_license_generator_v9_3.py `
  --uuid `
  --from-uuid "$uuid" `
  --product-id 1 `
  --product-date 24-11-01 `
  --activation 25-03-04 `
  --expiration 31-12-31 `
  --options all `
  --product "NS8B;NS8XAB;NS8XAC;NS8XAB" `
  -o inedit_uuid.xdat
```

### Wariant z ręcznym 4-znakowym `PersonalCode`
```powershell
python stampa_license_generator_v9_3.py `
  --uuid `
  --pcode 9EPA `
  --product-id 1 `
  --product-date 24-11-01 `
  --activation 25-03-04 `
  --expiration 31-12-31 `
  --options all `
  -o inedit_v9.xdat
```

---

## 3. Weryfikacja pliku przed wgraniem

Symuluje ścieżkę `VerifyCore_Full` (`--expect-product 1` musi odpowiadać `--product-id 1`):

```powershell
python stampa_license_generator_v9_3.py `
  --verify-file inedit_v9.xdat `
  --from-fingerprint Yc92sWisgC `
  --expect-product 1 `
  --keychain 0x41E
```

Oczekiwany wynik: `WYNIK KOŃCOWY: 0x0 — licencja AKTYWNA ✓`.

---

## 4. Instalacja z automatycznym backupem (`mtime` zachowany)

Katalog danych aplikacji to standardowo `C:\Users\Public\Documents\neoStampa 10`.

1. **Próbny przebieg (`--dry-run` — nic nie zmienia na dysku):**
   ```powershell
   python stampa_license_generator_v9_3.py `
     --uuid `
     --from-fingerprint Yc92sWisgC `
     --product-id 1 `
     --product-date 24-11-01 `
     --activation 25-03-04 `
     --expiration 31-12-31 `
     --options all `
     --product "NS8B;NS8XAB;NS8XAC;NS8XAB" `
     --install --dry-run `
     --data-dir "C:\Users\Public\Documents\neoStampa 10"
   ```

2. **Właściwe wgranie (tworzy kopię `inedit.xdat` i `INEDIT.ini` w `backup_xdat\<timestamp>\` z zachowaniem `mtime`):**
   ```powershell
   python stampa_license_generator_v9_3.py `
     --uuid `
     --from-fingerprint Yc92sWisgC `
     --product-id 1 `
     --product-date 24-11-01 `
     --activation 25-03-04 `
     --expiration 31-12-31 `
     --options all `
     --product "NS8B;NS8XAB;NS8XAC;NS8XAB" `
     --install `
     --data-dir "C:\Users\Public\Documents\neoStampa 10"
   ```

### Fallback (schemat `<Dongles>` + wpis `VIRTUAL` w `INEDIT.ini`)
Użyj tylko wtedy, gdy aplikacja nie wykrywa dongla automatycznie (`--write-ini` scala sekcje bez kasowania pozostałych wpisów i zachowuje oryginalny `mtime` pliku `INEDIT.ini`):

```powershell
python stampa_license_generator_v9_3.py `
  --uuid `
  --from-fingerprint Yc92sWisgC `
  --product-id 1 `
  --product-date 24-11-01 `
  --activation 25-03-04 `
  --expiration 31-12-31 `
  --options all `
  --schema both `
  --write-ini `
  --install `
  --data-dir "C:\Users\Public\Documents\neoStampa 10"
```

---

## 5. Komendy pomocnicze

* **Szybkie wyliczenie `PersonalCode` z Fingerprinta / seriala:**
  ```powershell
  python stampa_license_generator_v9_3.py --pcode-of Yc92sWisgC
  ```
* **Dekodowanie istniejącego klucza z pliku `.xdat`:**
  ```powershell
  $xml = [xml](Get-Content -Raw "C:\Users\Public\Documents\neoStampa 10\inedit.xdat")
  python stampa_license_generator_v9_3.py --decode "$($xml.Register.Activations.Activation[0].Code)"
  ```

---

## Uwagi techniczne
- **Nie edytuj ręcznie `INEDIT.ini` i nie kopiuj go zwykłym `copy`** — rekord `InSwUseDate` jest obfuskowany kluczem zależnym od `mtime` pliku. Do przywracania backupu używaj `robocopy "<backup>" "<cel>" /COPY:DAT`.
- **`--product-date`** dla klucza typu `9` musi być `<=` dacie kompilacji aplikacji (nowsza data wywołuje `Application too old`).
- **`--activation`** zapisywane w `seg3` ma 5 bitów na rok (maksymalnie `31`, czyli rok `2031`).
