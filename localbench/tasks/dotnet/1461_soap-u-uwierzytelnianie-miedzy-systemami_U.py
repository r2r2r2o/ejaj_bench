"""soap-u-uwierzytelnianie-miedzy-systemami — SOAP: wymiana komunikatów przez granicę organizacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-u-uwierzytelnianie-miedzy-systemami", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: wymiana komunikatów przez granicę organizacji",
             prompt=(
                 "Dwie organizacje wymieniają komunikaty przez granicę sieci. Opisz, jak zapewnić, "
                 "że każda strona wie, z kim rozmawia, że dane nie są czytelne po drodze i kto "
                 "może co wywołać."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "tożsamośc", "tozsamosc", "logowan", "token", "certyfikat", "kerberos"],
                 ["transport", "tls", "https", "szyfrowan", "szyfruj", "kanał"],
                 ["poziom komunikat", "na poziomie komunikatu", "podpis", "nagłów", "naglow", "kopert", "end-to-end"],
                 ["uprawnie", "autoryzacj", "rol", "zakres", "polityk"],
                 ["wygasa", "odświeżan", "odswiezan", "rotacj", "cykl", "sekret", "przechowywan"],
             ]),
             solution=(
                 "Trzy warstwy: (1) UWIERZYTELNIENIE — obie strony dowodzą TOŻSAMOŚCI: "
                 "CERTYFIKAT klienta albo TOKEN z serwera autoryzacji (np. KERBEROS w domenie), z "
                 "weryfikacją, że certyfikat jest zaufany i nie WYGASŁ; (2) poufność w "
                 "TRANSPORCIE — TLS na całym KANALE, najlepiej wymuszony i z aktualnymi wersjami; "
                 "(3) ochrona samego komunikatu: PODPIS i/lub SZYFROWANIE na POZIOMIE KOMUNIKATU "
                 "(części KOPERTY, NAGŁÓWKI) daje ochronę END-TO-END, także gdy po drodze stoi "
                 "pośrednik kończący TLS. AUTORYZACJA: POLITYKA po stronie usługi określa, jakie "
                 "OPERACJE i jaki ZAKRES danych wolno danemu podmiotowi — samo uwierzytelnienie "
                 "nie wystarcza. Utrzymanie: SEKRETY i klucze nie w konfiguracji w repozytorium, "
                 "lecz w PRZECHOWYWANIU zarządzanym; ROTACJA kluczy i certyfikatów w CYKLU; TOKENY z "
                 "krótkim czasem życia i ODŚWIEŻANIEM. Typowe błędy: zaufanie dowolnemu "
                 "certyfikatowi, jeden współdzielony SEKRET dla wszystkich integracji, brak "
                 "rozróżnienia środowisk."
             ),
             expect="Uwierzytelnienie certyfikatem/tokenem, TLS w transporcie, podpis/ szyfrowanie komunikatu, autoryzacja polityką, rotacja sekretów.")
]


def fill() -> None:
    register(_T)
