# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-h-kontrakt-wiadomosci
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wcf-h-kontrakt-wiadomosci — WCF: kontrakt komunikatu a serializacja (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wcf-h-kontrakt-wiadomosci', domain='wcf', level=4, tags=["edge", "statyczna"],
             title='WCF: kontrakt komunikatu a serializacja (H)',
             prompt='Serwis WCF zwraca obiekt z prywatnym polem — klient go nie widzi, choć pole ma wartość. Jaki mechanizm o tym decyduje?',
             max_tokens=900,
             evaluator=must_have([
                 ['datacontract', 'datamember', 'kontrakt danych'],
                 ['publiczn', 'wlasciwosc', 'właściwości', 'propercj'],
                 ['serializacj', 'serializow'],
                 ['xmlserializer', 'datacontractserializer', 'atrybut'],
             ]),
             solution='Domyślnym serializatorem WCF jest DataContractSerializer, który bierze pod uwagę WYŁĄCZNIE to, co jest oznaczone [DataMember] w typie z [DataContract] — a gdy atrybutów nie ma, stosuje regułę „publiczne pola i właściwości”. PRYWATNE pole nie ma [DataMember], więc nie trafia do komunikatu — nawet jeśli w obiekcie ma wartość. Naprawa: dodaj [DataMember] (klasa musi mieć [DataContract]) albo udostępnij wartość przez publiczną właściwość. Druga strona: [DataMember] można nadać polu prywatnemu — wtedy jest serializowane, choć nie jest widoczne w kodzie klienta. Uwaga na XmlSerializer (używany przy [XmlSerializerFormat] i w starych usługach ASMX): on serializuje tylko PUBLICZNE składowe i ignoruje [DataMember]. Reguła: kontrakt danych to osobna decyzja od widoczności w C#.',
             expect="""DataContractSerializer serializuje tylko [DataMember] (a bez atrybutów — publiczne składowe). Prywatne pole bez atrybutu nie wejdzie do komunikatu; dodaj [DataMember].

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: serializacj, serializow.""")
]


def fill() -> None:
    register(_T)
