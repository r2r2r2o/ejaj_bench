# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-u-uwierzytelnianie-maszynowe
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""grpc-u-uwierzytelnianie-maszynowe — gRPC: usługa udaje użytkownika, choć nie powinna

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-u-uwierzytelnianie-maszynowe", domain="grpc", level=6,
             tags=["statyczna"],
             title="gRPC: usługa udaje użytkownika, choć nie powinna",
             prompt=(
                 "Usługa pośrednia wywołuje kolejną w imieniu użytkownika, ale ma też własne "
                 "uprawnienia; w praktyce działa z pełnią praw i zaciera, kto o co prosił. "
                 "Opisz model tożsamości dla komunikacji maszynowej i jego słabe punkty."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wzajemn", "dwukierunkow", "mtls", "certyfikat", "tls", "tożsamośc usług", "tozsamosc uslug"],
                 ["delegacj", "w imieniu", "on-behalf", "przekaz", "token wymian", "impersonacj", "actor"],
                 ["zakres", "scope", "zawęzi", "zawezi", "audience", "grupa odbiorc", "tylko ta usługa"],
                 ["audyt", "ślad", "slad", "kto", "oryginaln", "oryginaln", "łańcuch", "lancuch", "log"],
                 ["wyga", "żywot", "zywt", "krótk", "krotk", "rotacj", "odwołan", "odwolan"],
             ]),
             solution=(
                 "Komunikacja maszynowa potrzebna jest na dwóch poziomach. (1) Tożsamość SAMEJ "
                 "USŁUGI: WZAJEMNE uwierzytelnienie przez mTLS z CERTYFIKATEM, który niesie "
                 "tożsamość usługi — to ona, nie adres IP, mówi „kim jesteś”. (2) DELEGACJA: "
                 "gdy usługa działa W IMIENIU użytkownika, powinna przekazać token o ZAWĘŻONYM "
                 "ZAKRESIE (wymiana tokenu, impersonacja z jawnym aktorem), a nie używać własnej "
                 "pełni praw. Wtedy w każdym żądaniu widać ORYGINALNEGO użytkownika i usługę "
                 "pośrednią — AUDYT pokazuje ŁAŃCUCH, a nie tylko ostatnie ogniwo. Słabe "
                 "punkty: zbyt szerokie ZAKRESY i brak sprawdzania GRUPY ODBIORCÓW (token "
                 "ważny wszędzie zamiast tylko tu); ŻYWOT tokenu za długi, brak ROTACJI "
                 "certyfikatów i brak możliwości ODWOŁANIA tożsamości; oraz sytuacja, w której "
                 "usługa buforuje cudzy token i używa go po fakcie — wtedy delegacja przestaje "
                 "odzwierciedlać rzeczywistość."
             ),
             expect="mTLS jako tożsamość usługi, delegacja z zawężonym zakresem i aktorem, audyt łańcucha, rotacja.")
]


def fill() -> None:
    register(_T)
