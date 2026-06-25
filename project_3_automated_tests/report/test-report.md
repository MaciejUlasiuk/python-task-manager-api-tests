# Test Report

## Cel

Pakiet testowy sprawdza najwazniejsze scenariusze biznesowe i bledy dla Task Manager API oraz podstawowe zachowanie prostego widoku HTML.

## Pokryte obszary

- rejestracja i logowanie
- refresh token
- pobieranie danych aktualnego uzytkownika
- tworzenie, odczyt, edycja, usuwanie i przypisywanie taskow
- paginacja i filtrowanie
- walidacja danych wejsciowych
- kontrola dostepu
- E2E dla formularza i filtrowania taskow

## Liczba testow

- API: 24 testy
- E2E Playwright: 4 testy
- Razem: 28 testow

## Uwagi

Testy API uruchamiane sa na odizolowanej bazie SQLite in-memory. Testy E2E korzystaja z prostego lokalnego serwera HTTP i statycznej strony testowej.

## Ostatnia weryfikacja

```text
Project #1 tests: 13 passed
Project #3 API tests: 24 passed
Project #3 E2E tests: 4 passed
npm audit: 0 vulnerabilities
```
