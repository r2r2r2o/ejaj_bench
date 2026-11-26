"""solid-srp-refactor — SOLID: SRP — rozbicie klasy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _solid_srp(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        # nazwa ZASADY (nie ma jej w treści) — inaczej wystarczy przepisać prompt
        "SRP nazwane": any(k in body for k in ("srp", "single responsibility", "jednа odpowiedzialn",
                                               "jedną odpowiedzialn", "jednej odpowiedzialn",
                                               "pojedynczej odpowiedzialn")),
        # konkretne NAZWY klas — wymóg zadania, nie da się zgadnąć z treści
        "nazwy klas": sum(1 for k in ("repository", "repozytor", "calculator", "kalkulator",
                                      "formatter", "formater", "renderer", "mailer", "sender",
                                      "fetcher", "client", "klient") if k in body) >= 2,
        # rozdzielenie odpowiedzialności jako WNIOSEK, nie powtórzenie
        "rozdzielenie": any(k in body for k in ("klas", "class"))
                        and any(k in body for k in ("każda", "kazda", "jedn", "osobn",
                                                    "rozdziel", "niezależn", "niezalezn")),
        # wysyłka jako osobna odpowiedzialność (mailer/sender to nazwa klasy, nie słowo z promptu)
        "wysyłka osobno": any(k in body for k in ("mailer", "sender", "notifier", "publisher",
                                                  "powiadom", "transport")),
        "wstrzykiwanie zależności": any(k in body for k in ("wstrzyk", "dependency injection",
                                                           "interfejs", "konstruktor")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="solid-srp-refactor", domain="programowanie", difficulty=3, lang="pl",
        title="SOLID: SRP — rozbicie klasy",
        prompt=(
            "Jedna klasa `ReportService` wykonuje cztery niezwiązane czynności: sięga po dane do "
            "zdalnego źródła, przelicza statystyki, składa dokument wyjściowy i rozsyła go "
            "odbiorcom. Opisz refaktoryzację: podaj nazwy 3-4 klas, ich odpowiedzialności i "
            "sposób ich łączenia. Nazwij zasadę, którą stosujesz. Maksymalnie 6 zdań."
        ),
        max_tokens=650,
        evaluator=lambda text, _r=(""): _solid_srp(text),
        solution='Zasada to SRP (Single Responsibility Principle): każda klasa ma JEDNĄ odpowiedzialność. Rozbij klasę na cztery klasy: ReportRepository (pobieranie danych przez klienta API), ReportCalculator (statystyki), ReportHtmlFormatter (formatowanie HTML) i ReportMailer (wysyłka e-mail). ReportService staje się cienkim orchestratorem, który dostaje te klasy przez wstrzykiwanie zależności (interfejsy w konstruktorze). Każda klasa jest osobna i można ją testować niezależnie.',
    )
]


def fill() -> None:
    register(_T)
