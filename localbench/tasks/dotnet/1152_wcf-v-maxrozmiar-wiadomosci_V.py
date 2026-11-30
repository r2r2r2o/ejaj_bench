# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-v-maxrozmiar-wiadomosci
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wcf-v-maxrozmiar-wiadomosci — WCF: duża wiadomość odrzucona przez serwer (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wcf-v-maxrozmiar-wiadomosci', domain='wcf',
             level=5,
             tags=['statyczna'],
             title='WCF: duża wiadomość odrzucona przez serwer (V)',
             prompt='Metoda działa dla małych żądań, a przy większych kończy się błędem komunikacji. Komunikat mówi o przekroczeniu limitu. Jakie limity trzeba podnieść razem i dlaczego same nie wystarczą?',
             max_tokens=950,
             evaluator=must_have([
                 ['maxreceivedmessagesize', 'maxreceive'],
                 ['maxarraylength', 'maxstringcontentlength', 'maxbytesperread'],
                 ['binding', 'konfiguracj', 'config'],
                 ['wszystkie', 'razem', 'spójn', 'spojn', 'kilka limitów', 'kilka limitow'],
             ]),
             solution='WCF ma KILKA niezależnych limitów rozmiaru i błąd pojawia się przy pierwszym przekroczonym: maxReceivedMessageSize (cała wiadomość), maxArrayLength i maxStringContentLength (pojedyncze elementy), a także maxBytesPerRead. Podniesienie tylko jednego nie pomaga, bo wiadomość zatrzyma się na następnym — dlatego trzeba je ustawić RAZEM, spójnie, w BINDINGU (w konfiguracji). Limity muszą być zgodne po obu stronach: klient też może odrzucić dużą odpowiedź. Praktyka: podnosić świadomie do wartości wynikającej z największego realnego ładunku, a nie „na maksa”, bo duże limity zwiększają ryzyko wyczerpania pamięci. Przy naprawdę dużych danych lepiej przenieść ładunek poza wiadomość (przekazanie referencji do pliku) niż rozdmuchiwać limity.',
             expect="""WCF ma KILKA niezależnych limitów rozmiaru i błąd pojawia się przy pierwszym przekroczonym: maxReceivedMessageSize (cała wiadomość), maxArrayLength i maxStringContentLength (pojedyncze elementy), a także maxBytesPerRead.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: binding, konfiguracj, config, wszystkie, razem, spójn, spojn, kilka limitów, kilka limitow.""")
]


def fill() -> None:
    register(_T)
