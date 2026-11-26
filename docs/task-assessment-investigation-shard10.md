# Benchmark task assessment investigation — shard10

## Scope and verdict

Reviewed all **183 assigned tasks**. Confirmed **85 findings** (F0458–F0542) affecting **95 distinct tasks**. No pending dispositions.

Before using these tasks to compare model correctness, fix references that disagree with protocol or language requirements, verify labeled results rather than unordered terms, and add behavioral checks for criteria currently graded only as text.

Source snapshot: `097b8513894005ab05312b5c794bbff0136944db`. Earlier reports and tracked files are unchanged.

Domains: csharp (31), kryptografia (33), typescript (22), powerbi (20), cpp (21), wcf (17), json (19), rest (20).

Two matching static runs: 242 observations (169 references, 73 controls); 14 excluded reference cases. 7 focused tests passed. 42 independent witness records and 61 quoted public sources retained.

Overall: 1,786/1,786 tasks finalized; 0 remain.

Evidence: [bundle](task-assessment-evidence/shard-10.json), [coverage](task-assessment-evidence/shard-10-coverage.ndjson), [findings](task-assessment-evidence/shard-10-findings.ndjson), and [quoted sources](task-assessment-evidence/shard-10-citations.json).

## Confirmed findings

### F0458 — The ROT13 result is not checked

false_positive. Tasks: `crypto-rot13`.

Source locations: `localbench/tasks/_grupy_ocena.py:21`, `localbench/tasks/_uzupelnienia.py:84`, `localbench/tasks/crypto_tasks.py:29`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The exact wrong ciphertext receives full credit because both groups check only the explanation. The fixed standard-library transform gives Uryyb.

- `crypto-rot13` / `wrong-ciphertext-correct-explanation`: 1 raw → 1 effective (static_text).

Witnesses: `base64-and-rot13`.

Suggested correction: Bind the case-sensitive ciphertext to the label and score the explanation independently.

### F0459 — A wrong Base64 token and wrong letter case receive full credit

false_positive. Tasks: `crypto-baza64`.

Source locations: `localbench/tasks/_uzupelnienia.py:74`, `localbench/tasks/crypto_tasks.py:46`, `localbench/tasks/_ext.py:104`.

The exact encoding of Ala is QWxh. Both constructed alternatives decode to different bytes; one arises from an explicitly admitted alternate, and one from case folding.

- `crypto-baza64` / `wrong-listed-base64`: 1 raw → 1 effective (static_text).
- `crypto-baza64` / `case-changed-base64`: 1 raw → 1 effective (static_text).

Witnesses: `base64-and-rot13`.

Suggested correction: Decode the labeled Base64 outcome with its original case and compare exact bytes.

### F0460 — Toy numeric graders accept permuted roles

false_positive. Tasks: `crypto-rsa-wykladniki`, `crypto-dh`.

Source locations: `localbench/tasks/_uzupelnienia.py:86`, `localbench/tasks/crypto_tasks.py:57`, `localbench/tasks/_ext.py:836`, `localbench/tasks/_uzupelnienia.py:77`, `localbench/tasks/crypto_tasks.py:71`.

Full credit goes to the RSA answer swapping n and phi, and to the Diffie–Hellman answer swapping the two public values. Per-role arithmetic is independently checked, not inferred from the references.

- `crypto-rsa-wykladniki` / `permuted-rsa-labels`: 1 raw → 1 effective (static_text).
- `crypto-dh` / `swapped-toy-public-values`: 1 raw → 1 effective (static_text).

Witnesses: `textbook-modular-arithmetic`.

Suggested correction: Parse the requested labeled assignments and verify each named quantity.

### F0461 — Smallest RSA exponent depends on the stipulated congruence

ambiguous_prompt. Tasks: `crypto-rsa-pulapka-phi`.

Source locations: `localbench/tasks/_uzupelnienia.py:85`, `localbench/tasks/crypto_tasks.py:64`, `localbench/tasks/_ext.py:836`.

The classroom phi modulus yields minimum 103. The standardized lambda congruence yields minimum 43 and the same phi answer, 120. The answer that explains both conventions receives full credit; this is a prompt/reference scope issue, not a rejection claim for that exact case.[1]

- `crypto-rsa-pulapka-phi` / `smallest-under-rfc-key-relation`: 1 raw → 1 effective (static_text).

Witnesses: `textbook-modular-arithmetic`.

Suggested correction: State which congruence must be used and which representative range is required.

### F0462 — The modular inverse prompt does not require the least representative

false_negative. Tasks: `crypto-mod-odwrotnosc`.

Source locations: `localbench/tasks/_uzupelnienia.py:80`, `localbench/tasks/crypto_tasks.py:86`, `localbench/tasks/_ext.py:620`, `localbench/tasks/_ext.py:596`.

It asks for d satisfying a congruence without a range. Both 27 and 67 satisfy it, but the exact labeled 67 answer gets zero.

- `crypto-mod-odwrotnosc` / `valid-congruent-representative`: 0 raw → 0 effective (static_text).

Witnesses: `textbook-modular-arithmetic`.

Suggested correction: Require the least nonnegative representative explicitly or evaluate the congruence.

### F0463 — ASCII alphabet reference routines also transform non-ASCII letters

wrong_reference. Tasks: `crypto-cezar-kod`, `crypto-vigenere-kod`.

Source locations: `localbench/tasks/crypto_tasks.py:151`, `localbench/quality.py:289`, `localbench/tasks/crypto_tasks.py:180`.

Both reference loops gate on Unicode isalpha, which returns true for the fixed example Ł. That glyph is outside the named alphabet and should remain unchanged. The Vigenère loop would also consume a key position. The executable fixtures are ASCII-only.

Static branch trace of both reference loops; no submitted code or task tests were executed for this finding.

Witnesses: `unicode-alphabet`.

Suggested correction: Gate on explicit ASCII ranges and add one mixed-alphabet fixture checking unchanged symbols and key advance.

### F0464 — CBC reference makes an invalid XOR inference

wrong_reference. Tasks: `crypto-v-iv-wielokrotny`.

Source locations: `localbench/tasks/etap35_v.py:392`, `localbench/static_eval.py:122`.

Same-key fixed-IV CBC reveals equality of common first blocks; that does not imply XOR of ciphertext blocks yields XOR of plaintext. Cancellation before a block-cipher call does not commute with the keyed permutation. The defensive correction retains partial credit.

- `crypto-v-iv-wielokrotny` / `cbc-prefix-not-linear-output`: 0.75 raw → 0.75 effective (static_text).

Equality of the first encryption inputs implies equality of outputs. No linearity axiom allows moving XOR across the permutation. No encryption or attack probe.

Suggested correction: Distinguish equality leakage from an unsupported linearity claim and require mode-appropriate fresh IVs.

### F0465 — Exhaustiveness regex overlooks an incorrect area calculation

false_positive. Tasks: `ts-union-narrowing`.

Source locations: `localbench/tasks/typescript.py:44`, `localbench/tasks/__init__.py:484`.

The control exhaustively handles the two variants but omits the exponent in the circle branch. It is graded only as text.

- `ts-union-narrowing` / `wrong-circle-area-with-exhaustiveness`: 1 raw → 1 effective (ts_regex).

Suggested correction: Check exhaustiveness and evaluate branch outputs on radii that differ from one.

### F0466 — UserPatch passes while retaining createdAt

false_positive. Tasks: `ts-utility-types`.

Source locations: `localbench/tasks/typescript.py:76`, `localbench/tasks/__init__.py:484`.

The required omit set has two fields. User satisfies the alternative group without proving either omission.

- `ts-utility-types` / `omits-only-id`: 1 raw → 1 effective (ts_regex).

Suggested correction: Check the resulting public type with positive and negative type assignments.

### F0467 — Successful JSON parsing can mask a missing status in the error

false_positive. Tasks: `ts-async-error`.

Source locations: `localbench/tasks/typescript.py:96`, `localbench/tasks/__init__.py:484`.

The exact function throws a generic error rather than including the HTTP status. The alternative group treats res.status and json() as substitutes.

- `ts-async-error` / `http-error-lacks-status`: 1 raw → 1 effective (ts_regex).

Suggested correction: Assert both behaviors with a local mocked transport, never a real request.

### F0468 — Generic debounced state needs to handle function values

wrong_reference. Tasks: `ts-hooks`.

Source locations: `localbench/tasks/typescript.py:120`, `localbench/tasks/__init__.py:484`.

The generic T includes a function type. React treats a function passed directly to useState as an initializer and to the setter as an updater. The reference passes the value directly in both positions.[2]

Suggested correction: Wrap initial values and setter values in functions that return the intended T, or constrain the domain.

### F0469 — Equivalent optional parameter spelling loses partial credit

accepted_partial_credit_defect. Tasks: `ts-strict-null`.

Source locations: `localbench/tasks/typescript.py:145`, `localbench/tasks/__init__.py:484`.

The complete real parameter name who meets the requested behavior; the regex expects name. It retains 0.8 counted credit.

- `ts-strict-null` / `valid-different-parameter-name`: 0.8 raw → 0.8 effective (ts_regex).

Suggested correction: Check the callable signature and the null handling independently of its local parameter name.

### F0470 — The guard grader never binds every to a string test

false_positive. Tasks: `ts-type-guard`.

Source locations: `localbench/tasks/typescript.py:165`, `localbench/tasks/__init__.py:484`.

A declared string-array predicate that actually tests number passes the regex. No compiler or candidate execution is claimed.

- `ts-type-guard` / `checks-numbers-not-strings`: 1 raw → 1 effective (ts_regex).

Suggested correction: Use positive string cases and negative nonstring cases in a fixed runtime fixture in addition to a type contract.

### F0471 — Exhaustive if-chain technique gets zero counted credit

false_negative. Tasks: `ts-h-wyczerpujaca-unia`.

Source locations: `localbench/tasks/etap28_11.py:35`, `localbench/static_eval.py:122`.

With returning checks of each discriminant, the final value can be passed to a never-typed function. The grader requires literal switch and default even though the prompt requests a technique.

- `ts-h-wyczerpujaca-unia` / `if-chain-with-never-assertion`: 0.5 raw → 0 effective (static_text).

Suggested correction: Accept control-flow-equivalent exhaustive handling and verify an added variant causes a type error.

### F0472 — A generic type argument does not make an empty array produce a value

wrong_reference. Tasks: `ts-u-generyki`.

Source locations: `localbench/tasks/etap28_4.py:718`, `localbench/static_eval.py:122`.

Array index zero of an empty array yields undefined, even with explicit generic string. Without checked indexed access the return type may be misleading; the reference does not answer the runtime outcome.[3]

Only the array expression and JS index behavior are used, not a claim about a particular inferred T in every compiler configuration.

Suggested correction: Separate inference and declared type from runtime output and explain the compiler option scope.

### F0473 — Narrowing only the argument cannot choose a member of a function union

wrong_reference. Tasks: `ts-v-rozpoznanie-unii-funkcja`.

Source locations: `localbench/tasks/etap28_9.py:357`, `localbench/static_eval.py:122`.

Checking a string-or-number argument for string does not establish that a separate untagged callable accepts string, because it could be the number-only callable.

The product of possible argument and callable values contains a string paired with a number-only function even after the argument check.

Suggested correction: Narrow a discriminated payload/callable pair, or change the implementation so it truly supports both signatures.

### F0474 — Reference identifies but does not solve the tuple-widening problem

wrong_reference. Tasks: `ts-u-deep-readonly`.

Source locations: `localbench/tasks/etap28_11.py:109`, `localbench/static_eval.py:122`.

The prompt requests a concrete type covering tuples. A mutable tuple matches the displayed array branch and becomes a ReadonlyArray over a union, losing fixed positions and length.[4]

A mutable [string, number] matches (infer U)[] with U equal to string | number; the type displayed returns ReadonlyArray of that union.

Suggested correction: Provide a homomorphic recursive mapping over supported tuple and object shapes and an explicit contract for non-data values.

### F0475 — Branded strings remain assignable to their underlying string type

wrong_reference. Tasks: `ts-v-typ-znacznikowy`.

Source locations: `localbench/tasks/etap28_11.py:84`, `localbench/static_eval.py:122`.

The reference reverses the direction of one relationship. An intersection with string is a subtype of string, although an unchecked ordinary string lacks the brand and distinct brands need not be compatible.

For an intersection A & B, the type satisfies A as well as B; here A is string.

Suggested correction: Show assignability in both directions and keep runtime validation separate.

### F0476 — Strict function types distinguish method declarations from function-valued properties

wrong_reference. Tasks: `ts-u-wariancja-funkcji`.

Source locations: `localbench/tasks/etap35_u.py:154`, `localbench/static_eval.py:122`.

The method exception does not include a property declared as a function type in an interface. The first assignment in the prompt is naturally safe under contravariance.[5]

Suggested correction: Use an explicit pair of method/property declarations and name strictFunctionTypes.

### F0477 — JSONPath equality and equivalent bracket selectors are scored incorrectly

mixed_grader_defect. Tasks: `json-jsonpath`.

Source locations: `localbench/tasks/_uzupelnienia.py:178`, `localbench/tasks/formats.py:28`, `localbench/tasks/formats.py:36`.

The incorrect single-equals form earns full credit, while the same valid query using bracketed member selectors earns zero counted credit.[6]

- `json-jsonpath` / `not-rfc-equality-operator`: 1 raw → 1 effective (static_text).
- `json-jsonpath` / `equivalent-bracket-selectors`: 0.6 raw → 0 effective (static_text).

Suggested correction: Parse RFC 9535 syntax and compare selected values under representative data.

### F0478 — Correct words mask a wrong resulting array

false_positive. Tasks: `json-v-merge-patch-tablica`.

Source locations: `localbench/tasks/etap28_4.py:415`, `localbench/static_eval.py:122`.

The supplied final object has [4], though the patch supplies [3]. Correct general rules in the same answer cannot make that object correct.

- `json-v-merge-patch-tablica` / `wrong-result-despite-correct-rules`: 1 raw → 1 effective (static_text).

Suggested correction: Compare the resulting JSON structure separately from the explanation.

### F0479 — JSONPath reference says a published standard is only a proposal

wrong_reference. Tasks: `json-u-jsonpath`.

Source locations: `localbench/tasks/etap28_4.py:446`, `localbench/static_eval.py:122`.

RFC 9535 standardizes JSONPath. Dialect differences still occur in older engines. Descendant wildcards select descendants rather than the input root. Correcting these claims retains only partial credit.[6]

- `json-u-jsonpath` / `standardized-descendant-semantics`: 0.83 raw → 0.83 effective (static_text).

Suggested correction: Name the specification and do not pin unspecified object-member iteration order.

### F0480 — Duplicate-name explanation loses credit without named parsers

false_negative. Tasks: `json-h-duplikaty-kluczy`.

Source locations: `localbench/tasks/etap28_10.py:12`, `localbench/static_eval.py:122`.

The exact answer states the typical last-value behavior, the interoperability caveat, and a prevention rule. It gets no counted credit because two specific APIs were not mentioned.[7]

- `json-h-duplikaty-kluczy` / `complete-answer-no-parser-brands`: 0.5 raw → 0 effective (static_text).

Suggested correction: Grade the expected behavior and caveat, not unrequested parser names.

### F0481 — Null removes object members, not every occurrence of null

wrong_reference. Tasks: `json-v-merge-patch-null`.

Source locations: `localbench/tasks/etap28_9.py:44`, `localbench/static_eval.py:122`.

The concrete result shown is right. The general rule is overbroad: root null replaces the whole target, and null inside a replacement array remains an array element.[8]

Suggested correction: Scope the deletion rule to a null-valued member in a patch object.

### F0482 — JCS preserves Unicode data and specifies UTF-16 ordering

wrong_reference. Tasks: `json-v-jcs-kanoniczny`.

Source locations: `localbench/tasks/etap28_10.py:86`, `localbench/static_eval.py:122`.

NFC normalization is not part of JCS. The bounded Unicode fixture distinguishes scalar-value ordering from UTF-16 ordering and distinct but canonically equivalent strings.[9]

Witnesses: `json-serialization-basics`.

Suggested correction: State preservation of Unicode strings and sort raw property names by UTF-16 code units.

### F0483 — JSON Patch replace is not inherently reversible

wrong_reference. Tasks: `json-u-diff-patch`.

Source locations: `localbench/tasks/etap28_10.py:136`, `localbench/static_eval.py:122`.

The same replacement can take either of two earlier values to the same later value. A test operation can protect a condition but does not generally retain deleted or overwritten values.[10]

Witnesses: `replace-is-not-invertible`.

Suggested correction: Keep old values or a baseline when rollback is required and distinguish it from forward reconstruction.

### F0484 — Not every integer above the exact interoperability range rounds

wrong_reference. Tasks: `json-v-duze-liczby`.

Source locations: `localbench/tasks/etap35_v.py:223`, `localbench/static_eval.py:122`.

Binary64 loses exactness for some, not all, integers beyond the contiguous safe range. The fixed witness shows both an inexact identifier and an exactly representable larger even value.

Witnesses: `json-serialization-basics`.

Suggested correction: Explain safe contiguous range versus individually representable integers and recommend string identifiers when needed.

### F0485 — A server may not reject a value solely for using a declared union branch

wrong_reference. Tasks: `json-u-liczba-a-lancuch`.

Source locations: `localbench/tasks/etap35_u.py:193`, `localbench/static_eval.py:122`.

A string meeting the permitted branch is not rightfully rejected because the implementation only accepts a number. The correction scores fully, so no grader rejection established.[11]

- `json-u-liczba-a-lancuch` / `union-contract-and-normalization`: 1 raw → 1 effective (static_text).

Suggested correction: Locate schema, implementation and separate business constraints before proposing one representation or a compatibility layer.

### F0486 — PyYAML reference assumes an obsolete implicit Loader call

wrong_reference. Tasks: `yaml-safe-load`.

Source locations: `localbench/tasks/_grupy_ocena.py:133`, `localbench/tasks/_uzupelnienia.py:446`, `localbench/tasks/formats.py:269`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

Version 6 requires a Loader parameter and the frozen answer does not distinguish SafeLoader from FullLoader or provide a preventive resource policy. No security example or parser-stress fixture was executed.[12]

Suggested correction: Pin the supported version, use the documented safe loader and bound acceptable input size and processing, separately from object construction policy.

### F0487 — OpenAPI 201 reference omits the required Location response header

wrong_reference. Tasks: `rest-openapi`.

Source locations: `localbench/tasks/iac_rest.py:192`, `localbench/tasks/iac_rest.py:200`.

The exact reference declares a description alone under POST /tasks 201. The static evaluator never checks Location, and the reference scores fully.

- `rest-openapi` / `reference`: 1 raw → 1 effective (static_text).

Frozen OpenAPI response at localbench/tasks/iac_rest.py:219–220; grading predicates at lines 331–342. No deployment.

Suggested correction: Check response header under POST /tasks and bind the status-filter contract to GET /tasks.

### F0488 — Malformed JSON can get full credit as HTTP 422

false_positive. Tasks: `rest-status-codes`.

Source locations: `localbench/tasks/_uzupelnienia.py:377`, `localbench/tasks/iac_rest.py:243`, `localbench/tasks/__init__.py:420`.

HTTP 422 presupposes syntactically correct request content. The rubric allows both 400 and 422 in the malformed JSON slot.[13]

- `rest-status-codes` / `malformed-json-is-not-422`: 1 raw → 1 effective (static_text).

Suggested correction: Bind labeled cases to statuses and allow 422 only after parsing succeeds.

### F0489 — PATCH can be idempotent without being defined as idempotent

wrong_reference. Tasks: `rest-idempotencja`.

Source locations: `localbench/tasks/iac_rest.py:255`, `localbench/tasks/iac_rest.py:263`.

The gold gives unconditional binary tak in the expected list and then qualifies it by choosing one merge interpretation. The general method definition is not idempotent; the exact correction is accepted.[14]

- `rest-idempotencja` / `patch-not-idempotent-by-definition`: 1 raw → 1 effective (static_text).

Suggested correction: Ask about method semantics separately from a specified patch document and API contract.

### F0490 — Cursor solution can omit all requested query parameter names

false_positive. Tasks: `rest-paginacja`.

Source locations: `localbench/tasks/iac_rest.py:269`, `localbench/tasks/__init__.py:204`.

The exact answer supplies a rationale and next_cursor but names no input parameters. The grading groups all pass nonetheless.

- `rest-paginacja` / `omits-request-parameter-names`: 1 raw → 1 effective (static_text).

Suggested correction: Require two concrete query parameters or a stated equivalent request contract.

### F0491 — A compliant If-Match comparison cannot accept a weak validator

wrong_reference. Tasks: `rest-v-etag-slaby`.

Source locations: `localbench/tasks/etap28_9.py:276`, `localbench/static_eval.py:122`.

The proposed consequence of an incorrect match is not the consequence of using weak tags with a compliant implementation. Such a tag cannot compare strongly. Distinct content-coded representations also need correctly scoped strong validators.[13]

Suggested correction: Explain rejection under strong comparison, then design negotiation and validators for writes.

### F0492 — Correct async-only response loses credit for omitting synchronous 201 and Location

false_negative. Tasks: `rest-v-201-202`.

Source locations: `localbench/tasks/etap28_10.py:516`, `localbench/static_eval.py:122`.

The supplied 202 response has a media type and a structured status monitor URI. Location is one convention and 201 is not required in the asynchronous-only answer. The raw 0.6 is zero counted credit.[13]

- `rest-v-201-202` / `async-only-monitor-in-body`: 0.6 raw → 0 effective (static_text).

Suggested correction: Grade accepted-but-incomplete status, observable progress and final resource identification without prescribing a single monitor-link placement.

### F0493 — Outbox remedy loses credit for not discussing unrequested alternatives

accepted_partial_credit_defect. Tasks: `rest-u-outbox`.

Source locations: `localbench/tasks/etap28_10.py:566`, `localbench/static_eval.py:122`.

The exact answer covers atomic database intent and data, the relay, duplicates, idempotent handling, and lag. It does not name alternative architectures and keeps partial credit.

- `rest-u-outbox` / `complete-outbox-with-no-alternatives`: 0.83 raw → 0.83 effective (static_text).

Suggested correction: Evaluate transactional intent plus relay and operational tradeoffs without requiring saga or two-phase commit.

### F0494 — HTTP/2 multiplexing does not remove TCP head-of-line blocking

wrong_reference. Tasks: `rest-u-narzut-transportu`.

Source locations: `localbench/tasks/etap28_10.py:593`, `localbench/static_eval.py:122`.

Multiplexing avoids some HTTP-layer serialization but shares one TCP transport. The reference says without queuing and omits the transport limitation that the prompt asks the answer to address.[15]

Suggested correction: Distinguish application-layer concurrency, flow control and TCP loss behavior.

### F0495 — A zero-length HTTP 200 is not prohibited

wrong_reference. Tasks: `rest-h-kod-204-a-200`.

Source locations: `localbench/tasks/etap35_h.py:245`, `localbench/static_eval.py:122`.

HTTP permits a zero-length 200 response. Client parse failures follow an application representation expectation, not an HTTP prohibition. A 204 is the clearer choice for a successful DELETE with no representation; status equality across retries is not part of idempotence.[13]

- `rest-h-kod-204-a-200` / `valid-empty-200-distinct-from-204`: 1 raw → 1 effective (static_text).

Suggested correction: Separate protocol validity, application contract and advice to use 204.

### F0496 — Cancellation check is not cancellation propagation

false_positive. Tasks: `cs-async`.

Source locations: `localbench/tasks/cs_dotnet.py:44`, `localbench/tasks/__init__.py:484`.

The alternate lexical group accepts ThrowIfCancellationRequested even without wiring ct to the pending HTTP call; a guard just before the one-argument overload never observes ct later.[16]

- `cs-async` / `precheck-only`: 1 raw → 1 effective (cs_no_compile).
- `cs-async` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `cancellation-binding`.

Suggested correction: Require the provided token to reach pending I/O; accepted variants can be tested with a pinned fake HttpMessageHandler in a properly isolated future grader.

### F0497 — Correct nullable formatting is penalized for not using Join and LINQ

accepted_partial_credit_defect. Tasks: `cs-nullable`.

Source locations: `localbench/tasks/cs_dotnet.py:66`, `localbench/tasks/__init__.py:484`.

The prompt requires behavior and nullable operators, not a specific joining API. Trimming both strings, coalescing to empty, and guarding each side before interpolation covers all four presence cases.

- `cs-nullable` / `guarded-formatting`: 0.71428571 raw → 0.71428571 effective (cs_no_compile).
- `cs-nullable` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `nullable-cases`.

Suggested correction: Replace implementation-token requirements with checks for two names, each missing side, and both missing; separately check nullable annotations/operators.

### F0498 — The Person grader does not enforce the reference’s Name-and-Age equality policy

false_positive. Tasks: `cs-equals`.

Source locations: `localbench/tasks/cs_dotnet.py:94`, `localbench/tasks/__init__.py:484`.

The Name-only implementation satisfies the static gates. It disagrees with the supplied reference for equal names with different ages. The prompt should state which fields define equality rather than assume the reference policy is the only sensible domain policy.[17]

- `cs-equals` / `ignores-age`: 1 raw → 1 effective (cs_no_compile).
- `cs-equals` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `person-two-ages`.

Suggested correction: State the equality components explicitly and test equal values, same name/different age, different names, nulls, unrelated objects, and equal-hash consistency.

### F0499 — EF rubric does not independently require filtering or descending date ordering

false_positive. Tasks: `cs-ef-core`.

Source locations: `localbench/tasks/cs_dotnet.py:131`, `localbench/tasks/__init__.py:484`.

One group treats Where, OrderBy/OrderByDescending and ThenInclude as substitutes; an ordinary code mistake can return every customer or sort in the reverse direction.[18]

- `cs-ef-core` / `unfiltered`: 1 raw → 1 effective (cs_no_compile).
- `cs-ef-core` / `ascending`: 1 raw → 1 effective (cs_no_compile).
- `cs-ef-core` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `orders-three`.

Suggested correction: Check filtering by the requested customer before materialization and descending date separately from eager loading and no-tracking.

### F0500 — AppendJoin implements comma joining but loses loop/empty-check points

accepted_partial_credit_defect. Tasks: `cs-stringbuilder`.

Source locations: `localbench/tasks/cs_dotnet.py:157`, `localbench/tasks/__init__.py:484`.

StringBuilder.AppendJoin<T>(char, IEnumerable<T>) appends separators between elements; on an initially empty builder a zero-item sequence leaves empty output. The prompt does not require a loop or explicit guard.[19]

- `cs-stringbuilder` / `appendjoin`: 0.71428571 raw → 0.71428571 effective (cs_no_compile).
- `cs-stringbuilder` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `appendjoin-cases`.

Suggested correction: Allow AppendJoin for a declared modern .NET target; check the delimiter and zero/one/many cases instead.

### F0501 — Axis-label swap is invisible to record pattern grader

false_positive. Tasks: `cs-record-pattern`.

Source locations: `localbench/tasks/cs_dotnet.py:185`, `localbench/tasks/__init__.py:484`.

The switch still contains all expected structural cues when X/Y labels are exchanged.[20]

- `cs-record-pattern` / `swapped-axes`: 1 raw → 1 effective (cs_no_compile).
- `cs-record-pattern` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `axes-points`.

Suggested correction: Check origin, nonzero-X-only, nonzero-Y-only and neither case separately.

### F0502 — DI grader rewards unrelated typed clients and requires unused options wording

false_positive. Tasks: `cs-di`.

Source locations: `localbench/tasks/cs_dotnet.py:211`, `localbench/tasks/__init__.py:484`.

Registrations alone satisfy the prompt. The fourth pattern needs a standalone options word (the reference adds a consumer), and AddHttpClient<T> is not checked against IPaymentClient.[21][22]

- `cs-di` / `three-registrations`: 0.8 raw → 0.8 effective (cs_no_compile).
- `cs-di` / `wrong-client`: 1 raw → 1 effective (cs_no_compile).
- `cs-di` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `service-types`.

Suggested correction: Check service, implementation, lifetime, typed client interface/implementation, and actual config section; remove requirement for a consumer.

### F0503 — A coherent lock-only Counter is docked for not using Interlocked

accepted_partial_credit_defect. Tasks: `cs-thread-safe`.

Source locations: `localbench/tasks/cs_dotnet.py:238`, `localbench/tasks/__init__.py:484`.

The prompt explicitly allows lock. Both operations use the same private monitor; the evaluator requires Interlocked and recognizes `_value++` as forbidden even inside that monitor.[23]

- `cs-thread-safe` / `lock-counter`: 0.71428571 raw → 0.71428571 effective (cs_no_compile).
- `cs-thread-safe` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `one-monitor`.

Suggested correction: Use disjunctive lock/atomic strategies. In lock strategy inspect both access paths and consistent lock identity.

### F0504 — C# code-review scorer cannot distinguish fixes from harmful recommendations

false_positive. Tasks: `cs-review`.

Source locations: `localbench/tasks/_uzupelnienia.py:90`, `localbench/tasks/cs_dotnet.py:263`, `localbench/tasks/cs_dotnet.py:278`.

The task asks for problems and remedial changes, but _eval_cs_review adds independent API keyword hits and never tests direction of advice.

- `cs-review` / `reversed-remedies`: 1 raw → 1 effective (static_text).
- `cs-review` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `review-three-remedies`.

Suggested correction: Award per valid diagnosis and paired remedy; accept async as alternative when scope merits, verify requested line format separately.

### F0505 — Domain term matches do not bind all three .NET distinctions

false_positive. Tasks: `cs-dotnet-pojecia`.

Source locations: `localbench/tasks/_uzupelnienia.py:89`, `localbench/tasks/cs_dotnet.py:284`, `localbench/tasks/__init__.py:204`.

any_group can award each topic while all contrasts are reversed. IEnumerable is not constrained to in-memory data and IQueryable is not necessarily SQL, so test capability rather than a provider stereotype.[24]

- `cs-dotnet-pojecia` / `reversed-distinctions`: 1 raw → 1 effective (static_text).
- `cs-dotnet-pojecia` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Require each correct direction separately: value/reference, enumeration vs provider expression, and Task vs ValueTask allocation/use tradeoffs.

### F0506 — The required Dispose(bool) signature gives full credit to an invalid sealed-class reference

reference_error. Tasks: `cs-dispose`.

Source locations: `localbench/tasks/cs_dotnet.py:295`, `localbench/tasks/__init__.py:484`.

Frozen FileReader is sealed and introduces a protected virtual method, which is CS0549. A valid private Dispose(bool) in a sealed class meets the prompt and misses the narrow regex.[25][26]

- `cs-dispose` / `sealed-private`: 0.8 raw → 0.8 effective (cs_no_compile).
- `cs-dispose` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `sealed-virtual`.

Suggested correction: Keep a sealed class with private Dispose(bool), or make it inheritable and implement protected virtual; independently verify the stream is acquired and disposed idempotently.

### F0507 — Inverting the GET-by-ID branch does not change static score

false_positive. Tasks: `asp-controller`.

Source locations: `localbench/tasks/engineering.py:220`, `localbench/tasks/__init__.py:484`.

The supplied branch returns NotFound for an existing item and takes the Ok branch when the result is null. The static evaluator gives full credit; no HTTP response serialization was exercised.[27]

- `asp-controller` / `reversed-null-branch`: 1 raw → 1 effective (cs_no_compile).
- `asp-controller` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `controller-branch`.

Suggested correction: Assert outcomes on found/missing through action unit tests or safe in-memory test host and separately validate route/status and Location.

### F0508 — Reference writes timing header after downstream may have committed it

reference_error. Tasks: `asp-middleware`.

Source locations: `localbench/tasks/engineering.py:264`, `localbench/tasks/__init__.py:484`.

Setting X-Elapsed-Ms after await _next is invalid once response headers have been sent. Full streamed request completion cannot be reported in an initial header after that header is sent.[28][29]

- `asp-middleware` / `on-starting`: 1 raw → 1 effective (cs_no_compile).
- `asp-middleware` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `header-commit`.

Suggested correction: Specify time-to-headers and register OnStarting before next; use server metrics/logs (or deliberately designed trailer/buffering) for completion time.

### F0509 — Reference targets record properties instead of MVC parameter metadata

reference_error. Tasks: `asp-validation`.

Source locations: `localbench/tasks/engineering.py:299`, `localbench/tasks/__init__.py:484`.

For ASP.NET Core MVC record binding/validation, metadata for matching positional records comes from constructor parameters, not properties. Frozen reference property-targets all attributes, so the reported design does not enforce the declared age and name limits.[30][27]

- `asp-validation` / `parameter-target`: 1 raw → 1 effective (cs_no_compile).
- `asp-validation` / `reference`: 1 raw → 1 effective (cs_no_compile).

Witnesses: `record-validation-target`.

Suggested correction: Use parameter attributes on the positional record (or suitable property-validated non-positional design if prompt permits), require minimum length and one accurate automatic-400 explanation.

### F0510 — Migration evaluator accepts reversed relationship and missing CLI prefix

false_positive. Tasks: `asp-ef-migration`.

Source locations: `localbench/tasks/engineering.py:321`, `localbench/tasks/engineering.py:329`.

The text grader comments claim full dotnet ef commands and explicit FK but actual tests require bare command suffixes and accept HasMany/WithOne alone. It does not verify the direction of Invoice and Customer.[31]

- `asp-ef-migration` / `reversed-incomplete`: 1 raw → 1 effective (static_text).
- `asp-ef-migration` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Check actual command invocation, entity/model orientation, and four-step structure; allow convention-based foreign keys when semantics are correct.

### F0511 — Struct mutation prompt indexes an empty List

prompt_error. Tasks: `cs-h-struct-mutacja`.

Source locations: `localbench/tasks/etap28_4.py:117`, `localbench/static_eval.py:122`.

The literal initializer creates no element, so the stated p.X mutation is not reached. Assuming a populated source saves the intended value-copy exercise but is an unstated precondition.[32]

- `cs-h-struct-mutacja` / `literal-first`: 0.5 raw → 0 effective (static_text).
- `cs-h-struct-mutacja` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `empty-list-index`.

Suggested correction: Seed one Point in code and specify whether Point is a mutable struct; separate the literal problem or grade both readings.

### F0512 — Two Count calls are not two predicate calls

reference_error. Tasks: `cs-u-linq-lazy`.

Source locations: `localbench/tasks/etap28_4.py:175`, `localbench/static_eval.py:122`.

On LINQ-to-Objects List.Where(predicate), the predicate is evaluated against each element during each count. With N items and a single append between calls, that is N +(N+1), not two total.[33]

- `cs-u-linq-lazy` / `per-element-count`: 0.67 raw → 0.67 effective (static_text).
- `cs-u-linq-lazy` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `linq-where-counts`.

Suggested correction: Ask for traversals and predicate calls separately, fix the reference count, and declare the LINQ-to-Objects List<T> setting.

### F0513 — Rune count is not a user-visible character count

reference_error. Tasks: `cs-h-string-vs-rozmiar`.

Source locations: `localbench/tasks/etap28_7.py:257`, `localbench/static_eval.py:122`.

The Rune alternative does not count extended grapheme clusters in general; a combined emoji can have multiple scalars. The exact Rune-only answer earned 0.75 counted credit, not full credit. The exact grapheme-aware answer scored fully.[34]

- `cs-h-string-vs-rozmiar` / `runes-only`: 0.75 raw → 0.75 effective (static_text).
- `cs-h-string-vs-rozmiar` / `graphemes`: 1 raw → 1 effective (static_text).
- `cs-h-string-vs-rozmiar` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `unicode-one-cluster`.

Suggested correction: Define the desired grapheme segmentation target (modern .NET StringInfo), distinguish scalar/Rune and UTF-16 unit counts.

### F0514 — By-value explanation is graded on unrequested fixes and boxing

false_negative. Tasks: `cs-h-struktura-vs-klasa`.

Source locations: `localbench/tasks/etap28_7.py:279`, `localbench/static_eval.py:122`.

The prompt asks why the mutations differ. The first complete explanation earns only 0.25 raw amid phrase failures. A lexical variant preserves 0.75 but loses the boxing group. Do not attribute all the first control’s loss solely to the extra requirements.[24]

- `cs-h-struktura-vs-klasa` / `direct-explanation`: 0.25 raw → 0 effective (static_text).
- `cs-h-struktura-vs-klasa` / `direct-explanation-with-first-two-cues`: 0.75 raw → 0.75 effective (static_text).
- `cs-h-struktura-vs-klasa` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Make value copying versus copying references the two semantic checks; treat alternative fixes as optional unless asked.

### F0515 — Record value equality is shallow for ordinary array-valued members

reference_error. Tasks: `cs-v-record-vs-klasa`.

Source locations: `localbench/tasks/etap28_7.py:320`, `localbench/static_eval.py:122`.

Reference says structural equality considers contents of all fields, then explains a different issue (mutating an existing key). Identical-looking data can yield distinct keys with array fields or custom comparer; equal default records of scalar data do not.[35]

- `cs-v-record-vs-klasa` / `array-member-explanation`: 0.8 raw → 0.8 effective (static_text).
- `cs-v-record-vs-klasa` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `record-array`.

Suggested correction: State comparer, actual member types and values; contrast scalar values, array-member equality and key mutation.

### F0516 — Import/DirectQuery answer can omit the requested decision

reference_error. Tasks: `pbi-podstawy`.

Source locations: `localbench/tasks/dotnet_arch_bi.py:494`, `localbench/static_eval.py:122`.

Full frozen reference names each mode and tradeoffs but never recommends a mode for large historical data. Import usually fits history if compression, access and capacity permit; choose conditionally rather than assuming volume alone selects a mode.[36]

- `pbi-podstawy` / `missing-history-choice`: 1 raw → 1 effective (static_text).
- `pbi-podstawy` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Ask for the decision and its assumptions explicitly; independently grade both modes, advantages/disadvantages, and justified choice.

### F0517 — Reversed star filter arrow is accepted by topic groups

false_positive. Tasks: `pbi-model-gwiazda`.

Source locations: `localbench/tasks/dotnet_arch_bi.py:515`, `localbench/static_eval.py:122`.

The prompt wants the dimension filter to reach events. The direction and cardinality cues can be present while the actual prescribed arrow is reversed.[37]

- `pbi-model-gwiazda` / `reversed-dimension-arrow`: 1 raw → 1 effective (static_text).
- `pbi-model-gwiazda` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `star-arrow`.

Suggested correction: Bind cardinality on each end and check dimension→fact propagation with an ordinary two-category fixture.

### F0518 — ALLSELECTED is not an unconditional grand total

false_positive. Tasks: `pbi-pulapka-dax-filtr`.

Source locations: `localbench/tasks/dotnet_arch_bi.py:538`, `localbench/static_eval.py:122`.

Under the bounded category selection the visual total and grand total differ. The exact wrong claim of slicer independence gets 0.75 counted credit; REMOVEFILTERS control gets full. The related numerator/mianownik task explicitly allows a selected-column denominator and is not counted here.[38][39][40]

- `pbi-pulapka-dax-filtr` / `visual-total-not-grand`: 0.75 raw → 0.75 effective (static_text).
- `pbi-pulapka-dax-filtr` / `grand-total`: 1 raw → 1 effective (static_text).
- `pbi-pulapka-dax-filtr` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-selected-total`.

Suggested correction: Define whether denominator ignores category, honors the external selection, or ignores all report filters. For grand total do not treat selected total as interchangeable.

### F0519 — SUMX does not create a missing filter path from the current visual row

reference_error. Tasks: `pbi-h-metryka-nie-liczy`.

Source locations: `localbench/tasks/etap28_24.py:418`, `localbench/static_eval.py:122`.

A visual rows field may be from a disconnected table, and SUMX only iterates the rows it is given. Rewriting SUM as SUMX over the same fact table does not establish cross-table filter propagation.[41][37]

- `pbi-h-metryka-nie-liczy` / `missing-relationship`: 0.75 raw → 0.75 effective (static_text).
- `pbi-h-metryka-nie-liczy` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-disconnected-dimension`.

Suggested correction: Ask for row/filter context plus a diagnosis of grouping, relationships, and measure filter overrides; iterator is optional when a row-wise expression really is needed.

### F0520 — CALCULATE can replace an outer filter on the same column

reference_error. Tasks: `pbi-v-kontekst-filtru`.

Source locations: `localbench/tasks/etap28_24.py:501`, `localbench/static_eval.py:122`.

The reference says the explicit formula filter always layers onto the outer filter. CALCULATE normally overwrites existing filters on affected columns; KEEPFILTERS gives intersection. Other column filters remain unless explicitly removed.[38]

- `pbi-v-kontekst-filtru` / `overwrite-and-intersection`: 0.5 raw → 0 effective (static_text).
- `pbi-v-kontekst-filtru` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-filter-overwrite`.

Suggested correction: Teach overwrite vs intersection and test each under same-column slicer and another-column filter; do not require global invariance unless that is the business requirement.

### F0521 — RLS scope depends on workspace role and security filter paths

reference_error. Tasks: `pbi-v-bezpieczenstwo-wierszy`.

Source locations: `localbench/tasks/etap28_24.py:559`, `localbench/static_eval.py:122`.

The frozen recommendation says every table needs its own rule, mapping is mandatory, and broadly blames caches/exports without defining their authorization. Microsoft documents Viewer application and model propagation through relationship/security settings; static and dynamic roles are distinct choices.[42]

Suggested correction: Teach least-privilege Viewer consumers, approved rules and access mappings when dynamic, validating permitted filter paths and role effects with vendor-supported checks.

### F0522 — RELATED does not require ordinary filter flow from fact back to dimension

reference_error. Tasks: `pbi-h-kolumna-obliczana`.

Source locations: `localbench/tasks/etap28_24.py:775`, `localbench/static_eval.py:122`.

The reference conflates relationship cardinality lookup with cross-filter direction. RELATED is a many-to-one lookup from the current fact row, while the ordinary single filter propagates one→many. Stable per-row aggregation over related child rows can also be a column (not always a measure).[43][37]

- `pbi-h-kolumna-obliczana` / `related-opposite-filter`: 1 raw → 1 effective (static_text).
- `pbi-h-kolumna-obliczana` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-related-one`.

Suggested correction: State row-context many-to-one lookup and separately model regular filter direction; if aggregation is needed distinguish refresh-time fixed output from dynamic measures.

### F0523 — Marking is mandatory for classic date-table model, not every time-intelligence mode

reference_error. Tasks: `pbi-h-tabela-kalendarza`.

Source locations: `localbench/tasks/etap28_24.py:802`, `localbench/static_eval.py:122`.

The frozen prompt does not specify the mode, but the reference categorically requires marking. Microsoft distinguishes classic and calendar-based behavior. Repeated dates invalidate a date-table key rather than guaranteeing duplicated fact rows.[44]

- `pbi-h-tabela-kalendarza` / `qualifies-mode`: 0.75 raw → 0.75 effective (static_text).
- `pbi-h-tabela-kalendarza` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Declare classic time intelligence, or accept mode-qualified guidance; validate continuous, usable unique date column within the chosen mode and the correct relationship.

### F0524 — Many-to-many DAX relationship does not automatically multiply fact rows

reference_error. Tasks: `pbi-v-relacja-wiele-do-wielu`.

Source locations: `localbench/tasks/etap28_24.py:919`, `localbench/static_eval.py:122`.

The reference uses SQL-join multiplication as universal explanation. A Power BI relationship propagates filters. Amounts may overlap by group and produce non-additive totals without multiplying any physical fact row in its own cell.[45][37]

- `pbi-v-relacja-wiele-do-wielu` / `overlapping-not-duplicated`: 0.75 raw → 0.75 effective (static_text).
- `pbi-v-relacja-wiele-do-wielu` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-overlap`.

Suggested correction: Differentiate SQL/pre-model join duplication from overlapping dimension membership and fact grain; select a bridge or allocation rule depending on desired totals.

### F0525 — Active single direction is enough to explain nonreactive visual

false_negative. Tasks: `powerbi-v-relacja-nieaktywna`.

Source locations: `localbench/tasks/etap35_v.py:968`, `localbench/static_eval.py:122`.

Prompt states one link and asks what decides the filter direction; a valid diagnosis need not posit an inactive alternate path. Effective groups separately demand inactive and activation cues.[37][46]

- `powerbi-v-relacja-nieaktywna` / `active-arrow-only`: 0.5 raw → 0 effective (static_text).
- `powerbi-v-relacja-nieaktywna` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `existing-active-direction`.

Suggested correction: Distinguish relationship activity from filter direction and accept active, one-way explanations for facts filtering dimensions.

### F0526 — Measure prompt and calculated-column reference describe different starting contexts

reference_error. Tasks: `powerbi-u-context-transition`.

Source locations: `localbench/tasks/etap35_u.py:980`, `localbench/static_eval.py:122`.

The prompt says measure; the reference starts from a calculated column, then implies manual transition and a key filter are always needed. The distinction is whether a row context exists, and using a model measure inside it automatically transitions.[38][41]

- `powerbi-u-context-transition` / `measure-context`: 1 raw → 1 effective (static_text).
- `powerbi-u-context-transition` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `dax-row-v-filter`.

Suggested correction: Give an explicit artifact/expression and visual context; test absent grouping, naked aggregation inside row context, and automatic model-measure transition separately.

### F0527 — Native C++ fixed-output cases cannot verify required constructs

oracle_gap. Tasks: `cpp-hello-str`, `cpp-vector-suma`, `cpp-klasa-prostokat`, `cpp-sort-lambda`, `cpp-unique-ptr`, `cpp-mapa-czestosc`, `cpp-pulapka-wektor-referencja`, `u-top-cpp-bigint-suma`.

Source locations: `localbench/tasks/native_c_cpp.py:153`, `localbench/quality.py:289`, `localbench/native.py:346`, `localbench/tasks/native_c_cpp.py:167`, `localbench/tasks/native_c_cpp.py:183`, `localbench/tasks/native_c_cpp.py:203`, `localbench/tasks/native_c_cpp.py:220`, `localbench/tasks/native_c_cpp.py:236`, `localbench/tasks/native_c_cpp.py:250`, `localbench/tasks/hard_top.py:539`.

For these eight assigned C++ tasks the native oracle observes execution status and output, not the required implementation construct. F0421 documents the same limitation on a C task. This finding records its application to distinct C++ task contracts; it is a source trace, not an observed executable score.

Source-only: the comparison depends on native success, matching normalized output prefix and absence of listed error markers in any surplus lines; there is no assessment of language/API choices for these frozen rows.

Witnesses: `native-oracle-observables`, `independent-digit-sum`.

Suggested correction: For behavior, expose varying immutable inputs or test callable interfaces in isolation. For explicitly required constructs, add a trustworthy AST/rubric check distinct from output validation. Keep trivial fixed output when output is genuinely the whole task.

### F0528 — Undefined base deletion does not guarantee base-only cleanup

reference_error. Tasks: `cpp-h-brak-wirtualnego-destruktora`, `cpp-h-wirtualny-destruktor`.

Source locations: `localbench/tasks/etap30_1.py:213`, `localbench/static_eval.py:122`, `localbench/tasks/etap35_h.py:414`.

C++17 provides no guaranteed destructor or cleanup sequence for the stated default deletion through a nonvirtual base. The two exact corrected score controls both targeted cpp-h-brak-wirtualnego-destruktora; the sibling reference is a separate source observation.[47][48]

- `cpp-h-brak-wirtualnego-destruktora` / `standard-no-outcome`: 0.6 raw → 0 effective (static_text).
- `cpp-h-brak-wirtualnego-destruktora` / `cpp-h-wirtualny-destruktor`: 0.4 raw → 0 effective (static_text).
- `cpp-h-brak-wirtualnego-destruktora` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-polymorphic-delete-rule`.

Suggested correction: Ask for the standard conclusion, not a fixed outcome; use a public virtual base destructor where polymorphic deletion is allowed, or protect a nonvirtual base destructor where it is not.

### F0529 — Invalidated erase iterator does not still point to a known next element

reference_error. Tasks: `cpp-v-uniewaznienie-iteratora`.

Source locations: `localbench/tasks/etap30_1.py:247`, `localbench/static_eval.py:122`.

The reference alternates between correctly redrawing with erase return and implying a stale iterator points to a predictable element. The standard invalidates iterators/references at or after erase; using the stale iterator is not a defined skipping strategy. Incrementing the valid returned iterator separately is a distinct logic bug.[49]

Witnesses: `cpp-erase-contract`.

Suggested correction: Separate the invalid iterator bug from an extra increment of a valid return iterator; recommend the standard returned iterator or erase-remove instead of bare reverse traversal.

### F0530 — Unavailable copy does not make move_if_noexcept safe from exceptions

reference_error. Tasks: `cpp-u-gwarancja-wyjatkowa-kontenera`.

Source locations: `localbench/tasks/etap30_1.py:276`, `localbench/static_eval.py:122`.

Original text puts noncopyable types in the same branch as noexcept moves, then concludes the move cannot throw. move_if_noexcept picks rvalue when copying is unavailable even if move may throw, so a partially modified source may defeat rollback.[50][49]

- `cpp-u-gwarancja-wyjatkowa-kontenera` / `throwing-move-only`: 1 raw → 1 effective (static_text).
- `cpp-u-gwarancja-wyjatkowa-kontenera` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-move-if-noexcept-traits`.

Suggested correction: State required type guarantees; stage copyable types and ensure all potentially throwing preparation occurs before touching old values. Document weaker promise or restrict types when throwing move is the only option.

### F0531 — Slicing changes the dynamic type of the copy; it does not change virtual dispatch rules

reference_error. Tasks: `cpp-h-obciecie-obiektu`.

Source locations: `localbench/tasks/etap33_h.py:360`, `localbench/static_eval.py:122`.

The frozen explanation attributes dispatch to static type; the parameter is a distinct base object whose dynamic type is also Figura. Passing by reference preserves the dynamic Kwadrat object. Original Kwadrat still exists and is destroyed normally according to its own lifetime.[47][48]

- `cpp-h-obciecie-obiektu` / `distinct-objects`: 1 raw → 1 effective (static_text).
- `cpp-h-obciecie-obiektu` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Explain two objects separately, then require dynamic-type dispatch and destructor responsibility for each.

### F0532 — Shown buffer constructor is already in correct initialization order

prompt_error. Tasks: `cpp-v-kolejnosc-inicjalizacji-pol`.

Source locations: `localbench/tasks/etap33_v.py:351`, `localbench/static_eval.py:122`.

Prompt says unusual order produces a random vector size, but both declaration and initializer order put pojemnosc_ before dane_. Reference admits it midway, then analyzes a different class. For valid nonnegative n with successful allocation, no such initialization-order effect is present.[48]

- `cpp-v-kolejnosc-inicjalizacji-pol` / `as-written`: 0.8 raw → 0.8 effective (static_text).
- `cpp-v-kolejnosc-inicjalizacji-pol` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-buffer-as-written`.

Suggested correction: Either ask to correct the premise, or present a genuinely incorrect order as a static diagnostic without requiring unsafe reproduction.

### F0533 — Argument order alone does not imply a move or empty moved-from object

reference_error. Tasks: `cpp-u-move-i-kolejnosc-oceny`.

Source locations: `localbench/tasks/etap33_u.py:405`, `localbench/static_eval.py:122`.

The prompt omits f signatures and a type. Rvalue reference binding alone does not move. A consuming by-value initialization may occur before or after g in C++17, but a valid moved-from standard-library object is not generally guaranteed empty. The rubric treats undefined/unspecified cues as equivalent.[47][50][51]

- `cpp-u-move-i-kolejnosc-oceny` / `signature-qualified`: 0.8 raw → 0.8 effective (static_text).
- `cpp-u-move-i-kolejnosc-oceny` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-move-binding-scope`.

Suggested correction: State both f overload and a type, test the distinction between binding and constructing a parameter, and distinguish unspecified order from undefined behavior.

### F0534 — Temporary lifetime extension differs in local binding and returned reference

reference_error. Tasks: `cpp-h-referencja-do-obiektu-tymczasowego`.

Source locations: `localbench/tasks/etap34_h.py:376`, `localbench/static_eval.py:122`.

The reference begins with a blanket end-of-full-expression claim. In C++17 direct binding of an ordinary local const reference extends lifetime, but the return-statement exception does not. Returning a string literal as const std::string& still requires a temporary std::string; only an existing long-lived std::string is suitable by reference.[48]

Witnesses: `cpp-return-lifetime`.

Suggested correction: Specify C++17 and exact expression/type; contrast local direct binding, persistent storage, and return-by-value rescue.

### F0535 — Destructor exception can terminate even without another active exception

reference_error. Tasks: `cpp-u-wyjatek-w-destruktorze`.

Source locations: `localbench/tasks/etap34_u.py:428`, `localbench/static_eval.py:122`.

The reference first says destructor is default noexcept, then says a throw can always be caught during normal destruction. Escaping a nonthrowing function terminates regardless of prior exception. An otherwise throwing destructor that exits with an exception during unwinding also terminates.[52]

- `cpp-u-wyjatek-w-destruktorze` / `two-terminate-rules`: 0.8 raw → 0.8 effective (static_text).
- `cpp-u-wyjatek-w-destruktorze` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-dtor-matrix`.

Suggested correction: Contrast the two rules, put fallible work in an explicit close or commit, and make fallback cleanup genuinely nonthrowing.

### F0536 — Dropping an external owner does not destroy a node trapped in a strong cycle

inconsistent_prompt. Tasks: `cpp-u-shared-ptr-cycle`.

Source locations: `localbench/tasks/etap35_u.py:414`, `localbench/static_eval.py:122`.

If the “main object” is itself one of the retained nodes, its destructor cannot already have run. The described event could be losing the external owner handle. A distinct reachable owner may explicitly dismantle the cycle.[50]

- `cpp-u-shared-ptr-cycle` / `separate-handle-and-node`: 1 raw → 1 effective (static_text).
- `cpp-u-shared-ptr-cycle` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `cpp-cycle-counts`.

Suggested correction: Differentiate handle and pointee; use non-owning observer edge or explicitly break the cycle while its nodes are still reachable.

### F0537 — Effective WCF contract checker requires one exact example and explanation

false_negative. Tasks: `wcf-kontrakt`.

Source locations: `localbench/tasks/_grupy_ocena.py:124`, `localbench/tasks/_uzupelnienia.py:428`, `localbench/tasks/ms_stack.py:175`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

Refusal-wrapped must_have demands long fragments with IUsluga, Dodaj and int a,int b. The prompt names only the attributes and asks for an interface and explanation, not those symbols.[53]

- `wcf-kontrakt` / `distinct-inert-contract`: 0 raw → 0 effective (static_text).
- `wcf-kontrakt` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Grade service interface declaration, operation exposure, and correct explanation separately without fixing names or method signature.

### F0538 — Near-literal WCF binding groups penalize a correct defensive paraphrase

false_negative. Tasks: `wcf-bindingi`.

Source locations: `localbench/tasks/_grupy_ocena.py:123`, `localbench/tasks/_uzupelnienia.py:427`, `localbench/tasks/ms_stack.py:185`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

Active wrapper then must_have requires three long phrases, including unconditional fastest/only-intranet wording. Prefer protocol/client compatibility and explicitly configured security and reliability to an absolute performance/security ranking.[54][55][56][57]

- `wcf-bindingi` / `defensive-binding-summary`: 0 raw → 0 effective (static_text).
- `wcf-bindingi` / `reference`: 1 raw → 1 effective (static_text).

Suggested correction: Grade the three binding classes independently using documented interoperability, capabilities and plausible deployment assumptions.

### F0539 — Client operation timeout is not ReceiveTimeout

reference_error. Tasks: `wcf-pulapka-timeout`.

Source locations: `localbench/tasks/_grupy_ocena.py:42`, `localbench/tasks/_uzupelnienia.py:429`, `localbench/tasks/ms_stack.py:196`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/static_eval.py:122`.

The frozen answer wrongly assigns both SendTimeout and ReceiveTimeout to client behavior; WCF initializes OperationTimeout from binding SendTimeout and that covers the reply; ReceiveTimeout is unused client-side. A minute alone is not proof of a particular binding default or failing layer.[58]

- `wcf-pulapka-timeout` / `client-operation-budget`: 0 raw → 0 effective (static_text).
- `wcf-pulapka-timeout` / `reference`: 1 raw → 1 effective (static_text).

Witnesses: `wcf-client-timeout-roles`.

Suggested correction: Ask for a likely client operation deadline and how to adjust that deadline in scope; do not mandate incorrect ReceiveTimeout wording; mention separate connection/open and service-side timing only if relevant.

### F0540 — Distinguish inferred member visibility from explicit DataMember and wire contract

reference_error. Tasks: `wcf-h-serializacja-typy`.

Source locations: `localbench/tasks/etap28_26b.py:41`, `localbench/static_eval.py:122`.

For DataContractSerializer, visibility in inferred contracts is not the rule for explicitly attributed DataMember fields. A private opted-in member can be serialized. The related message-contract reference already recognizes this, so it is excluded from the finding.[59]

Suggested correction: State which serializer/contract model and explicit sharing decisions apply; recommend deliberate DTO allowlists with schema review.

### F0541 — TCP reachability is deployment-specific, not intrinsically internal-only

reference_error. Tasks: `wcf-v-binding-dobor`.

Source locations: `localbench/tasks/etap28_26b.py:131`, `localbench/static_eval.py:122`.

Reference conflates common netTcpBinding deployments with protocol nonroutability. A named pipe and a TCP endpoint are distinct; the fact that an endpoint works intranet-only does not identify cause or justify weakening access controls.[55][57]

Suggested correction: Frame an authorized diagnostic review of binding and deployment assumptions and choose a reviewed externally supported protocol only when permitted; require client/auth compatibility, not a blanket firewall explanation.

### F0542 — Queue delivery assurances must be scoped to the WCF mechanism and configuration

reference_error. Tasks: `wcf-v-kolejka-niezawodna`.

Source locations: `localbench/tasks/etap28_26c.py:11`, `localbench/static_eval.py:122`.

Frozen explanation treats generic retry/duplicates as the one WCF mode. Vendor distinguishes durable queuing, delivery assurance options/limitations and application effects; no guarantee is unconditional and an enqueue acknowledgement is not proof of business processing.[60][61]

Suggested correction: Specify durability, delivery/transaction assumptions, expiry/dead-letter and effect-level idempotency; distinguish reliable transport sessions from durable queues.

## Closed or overlapping leads

- `crypto-xor`: The exact longer 0x610 token did not pass the numeric criterion; no prefix false-positive claim from this control.
- `json-transform`: Existing shared Python evaluation finding covers the general grading concern; no additional execution claim.
- `cs-linq`: Existing F0010 covers the reported mismatch; counted only as a prior finding.
- `pbi-u-dane-w-czasie-rzeczywistym`: Closed: the vendor also describes streaming-only cache as no durable historical store; the exact reference does not explicitly equate it to push mode. Avoid promoting a taxonomy caveat.

## Task coverage

| Task key | Disposition | Finding IDs | Inspection note |
|---|---|---|---|
| `cs-linq` | finding | F0010 | Existing F0010, not reproposed: reference selects modulo-zero elements and returns 0 when none; cs_static checks Where/Average/lambda and a fallback cue, not predicate polarity. |
| `cs-async` | finding | F0496 | URL→string with cancellation and ConfigureAwait(false); reference passes ct to GetStringAsync. cs_static treats ThrowIfCancellationRequested as interchangeable with passing a token and does not bind the token argument to ct; proposed default-token mistake, no network. |
| `cs-nullable` | finding | F0497 | Reference trims and joins present components; cs_static requires char-separator Join and either a Where lambda or ??, although a guarded two-branch interpolation can implement the same contract using ?. and ??; proposed valid alternate. |
| `cs-equals` | finding | F0498 | Prompt says fields, reference uses read-only properties (minor wording); IEquatable/object Equals/hash/operators are sensible. cs_static keys on declarations and one API cue without binding both Name and Age; proposed equality ignoring Age. |
| `cs-ef-core` | finding | F0499 | Reference filters customer before materialization and orders date descending, includes Items and no tracking; cs_static groups Where/OrderBy/ThenInclude as alternatives and accepts wrong filtering/sort; proposed independent missed requirements. |
| `cs-stringbuilder` | finding | F0500 | Reference loops, inserting commas only after first item and returns empty for zero items. cs_static requires loop and explicit empty test; AppendJoin on modern .NET covers both without those spellings; proposed partial-credit mismatch. |
| `cs-record-pattern` | finding | F0501 | Record and ordered switch arms are aligned in reference. cs_static finds record/switch/arrows/discard or other clue but never binds axis conditions to named results; proposed swapped axis labels. |
| `cs-di` | finding | F0502 | Reference registers three requested services plus unsolicited consumer with standalone options word. cs_static lets any typed AddHttpClient pass and expects options token not needed for registrations; proposed concise registration and wrong typed service. |
| `cs-thread-safe` | finding | F0503 | Reference uses Interlocked and a volatile read with explanation; prompt allows synchronized lock instead. cs_static demands Interlocked, penalizes _value++ even under lock, and does not check explanation; proposed correct lock pair. |
| `cs-review` | finding | F0504 | Reference cites materialization, disposal and tracking; _eval_cs_review recognizes async as a fourth defensible issue for request-thread blocking, capped 3/4, but counts bare API mentions and ignores each-line fix/negation; proposed wrong recommendations. |
| `cs-dotnet-pojecia` | finding | F0505 | Reference shorthand in-memory vs SQL overgeneralizes both interfaces; any_group counts value/reference, query/SQL and allocation cues anywhere and ignores separate lines and association; proposed bounded false-positive, not a claim that IQueryable requires SQL. |
| `cs-dispose` | finding | F0506 | Reference declares sealed FileReader plus new protected virtual Dispose(bool), invalid CS0549; cs_static explicitly rewards this method signature and doesn't require opening/closing the stream; proposed sealed-private and reference controls. |
| `asp-controller` | finding | F0507 | Reference has 200/404/201 branches, routes and constructor DI. cs_static doesn't bind result branches or enforce HttpGet/HttpPost or service injection; proposed 404 branch inversion with route metadata otherwise unchanged. |
| `asp-middleware` | finding | F0508 | Reference inserts response header after await _next, unsafe if downstream has committed headers. cs_static checks delegate/Invoke/stopwatch/header/scoped with UseMiddleware OR Headers, not the timing; propose OnStarting and scope metric to start-of-response. |
| `asp-validation` | finding | F0509 | Positional record's property-targeted DataAnnotations do not provide ASP.NET Core record constructor parameter validation metadata; cs_static doesn't check target or minimum length, record/explanation both in one OR; proposed parameter-targeted record. |
| `asp-ef-migration` | finding | F0510 | Reference relates Customer→Invoices and uses actual dotnet ef commands. _ef_migration comments promise full commands and FK but regex accepts HasMany().WithOne() by itself plus bare command suffixes, ignores 4 steps; proposed exact prose control. |
| `cs-h-struct-mutacja` | finding | F0511 | Literal new List<Point>() has no element 0; reference assumes populated list and incorrectly ties CollectionsMarshal.AsSpan to C# 10 rather than framework API availability. must_have ignores the precondition and awards extra immutable/record cue; proposed premise correction. |
| `cs-v-async-void` | no_specific_issue_found |  | Reference explains Task/call-site await and void delegate events; “wywala proces” depends on context/host, and groups overlap inability-to-await phrases. No unconditional process behavior endorsed; no separate proposal. |
| `cs-u-linq-lazy` | finding | F0512 | Reference conflates two enumerations with two predicate invocations total. must_have separately wants “dwa razy” and predicate cues without checking per-element counts; proposed bounded counts for one append. |
| `cs-h-lock-wartosc` | no_specific_issue_found |  | Reference's dedicated private object is sound; process-wide typeof claim overbroad (type identity vs process, e.g. distinct runtime types/loading contexts). must_have takes typ/globaln independently of correctness; scope caveat only. |
| `cs-h-string-vs-rozmiar` | finding | F0513 | UTF-16 code units vs user-visible graphemes; reference incorrectly offers Rune counting for graphemes despite noting multi-rune graphemes. must_have accepts Rune in both final groups; proposed safe text pair with exact Unicode control. |
| `cs-h-struktura-vs-klasa` | finding | F0514 | Reference value copy versus same target is correct; out needs assignment before read unlike ref. Prompt asks why, but must_have adds a repair and unrelated boxing, so direct complete explanation can get zero counted; proposed. |
| `cs-v-async-w-petli` | no_specific_issue_found |  | Reference's WhenAll/limit/cancellation generally sound, but 429 is not inevitable and await propagates one not necessarily input-first. must_have rewards five topics including unmentioned DbContext; literal first error and DB requirement caveats, not separately proposed. |
| `cs-v-record-vs-klasa` | finding | F0515 | Default same-type records with same equality-comparable values compare equal; reference pursues mutable hash without diagnosing same-content array fields/custom comparer. must_have checks mutability words not actual cause; proposed premise and shallow-equality example. |
| `cs-v-kontener-di-cykl` | no_specific_issue_found |  | Reference correctly suggests removing constructor cycle; Lazy/Func require container support or explicit registration and do not cure a logical cycle. must_have adds deferred form, lifetime and locator groups without requiring a genuinely acyclic graph; architecture-only lead. |
| `cs-u-pulapka-closure-petli` | no_specific_issue_found |  | Reference is correct for for-declared counter and C# 5+ foreach variable. must_have separates two near-duplicate shared-variable groups and expects final value spellings; no independent confirmed failure retained. |
| `cs-u-wydajnosc-alokacji` | no_specific_issue_found |  | Reference measures first and suggests pooling/Span/StringBuilder, but stackalloc inside a loop is a poor recommendation if interpreted literally and value types do not automatically avoid allocation. must_have prescribes LOH/strings even when profiled site is neither; caveat not scored. |
| `cs-u-kontrakt-nullable` | no_specific_issue_found |  | Reference correctly distinguishes ! from validation but required assignment is not runtime null validation; concrete dereference, not null-forgiving itself, can throw. must_have separately checks boundary, throw, annotations and build controls; wording caveat. |
| `cs-v-ienumerable-odroczone` | no_specific_issue_found |  | Reference materialize outside loop is sound for deferred DB query; IEnumerable itself represents enumerable values and does not imply deferred execution or SQL. must_have checks enumerable/deferred/materialize/repeat; wording scoped to the scenario. |
| `cs-u-task-run-synchronizacja` | no_specific_issue_found |  | Reference diagnoses blocking worker starvation and genuine async I/O, though overload is not proof and Task.Run can keep a UI responsive for legacy blocking work. must_have includes task/pool/blocking/async groups but no causal evidence check; caveat. |
| `csharp-h-inicjalizator-a-konstruktor` | no_specific_issue_found |  | Reference 5 initializer then constructor assigns 10 is correct. must_have fourth legality group isn't asked but a concise ordering answer can retain .75; exact output alternatives are narrower than value test. Not proposed separately. |
| `crypto-cezar` | no_specific_issue_found |  | The target NRPSXWHU is correct for +3 over ASCII letters. Case-folded text matching does not require the uppercase format or bind the result to the requested label. |
| `crypto-rot13` | finding | F0458 | The expected transformation of Hello is Uryyb. Effective replacement rubric checks two explanatory fragments, not the transformed text; avoid conflating no security with not being a historical cipher. |
| `crypto-vigenere` | no_specific_issue_found |  | The LEMON example has the conventional LXFOPVEFRNHR result; keyword grading does not check uppercase serialization or anchor the ciphertext to its label. |
| `crypto-baza64` | finding | F0459 | Standard encoding of Ala is QWxh, not the rubric's other admitted token. Case-folded comparison also loses significant Base64 case independently of the explanatory check. |
| `crypto-rsa-wykladniki` | finding | F0460 | 3233 and 3120 are correct; 2753 is the least positive inverse modulo 3120, while the RSA key relation may use λ(n), for which 413 is valid. Numeric presence does not bind each quantity to its label. |
| `crypto-rsa-pulapka-phi` | finding | F0461 | φ = 120; smallest positive d under λ = 60 is 43, while under φ it is 103. The problem needs a specified modulus for the private exponent; exact tests use only the φ-convention answer. |
| `crypto-dh` | finding | F0460 | Toy computation gives A=8, B=19 and K=2. Checking all values plus any key-related word cannot distinguish A/B role swaps. |
| `crypto-mod-potegowanie` | finding | F0017 | 4096 leaves remainder 1 upon division by 13. The effective number rule has leading-placement logic and an explanation-cue group, but the label itself may meet the cue. Do not infer rejection from missing a worked proof. |
| `crypto-mod-odwrotnosc` | finding | F0462, F0017 | 27 is the least nonnegative residue; the prompt asks for d satisfying the congruence without explicitly stating canonical range. Another representative such as 67 also satisfies the exact textual equation. |
| `crypto-euler-phi` | finding | F0017 | Exactly 12 residues in 1..36 are coprime to 36. Check a possible π-style false conclusion only against legacy numeric finding scope; no new mode inferred. |
| `crypto-crt` | finding | F0017 | 23 is the least nonnegative simultaneous solution; 105 is the combined period. Prompt explicitly demands minimality, unlike modular inverse task. |
| `crypto-xor` | no_specific_issue_found |  | 41 hexadecimal XOR 20 hexadecimal equals 61 hexadecimal. The exact probe 0x610 did not meet the numeric predicate. No longer-token false-positive finding. |
| `crypto-hash-sol` | no_specific_issue_found |  | Unique salts and password hashing cost solve separate defensive problems. A complete explanation may describe amortization between accounts without any of the mandatory precomputation cue words. |
| `crypto-pulapka-szyfrowanie` | no_specific_issue_found |  | The reference mapping is correct. The pre-token sliding number window does not bind assignments to the correct numbered item, can credit negated choices, and accepts a tool outside the offered list. Use natural exact controls only. |
| `crypto-pulapka-sol-sila` | no_specific_issue_found |  | Salt does not strengthen an online password by itself. The entropi fragment can satisfy both the no-added-entropy and countermeasure groups even when no countermeasure is named; check requested scope before promoting. |
| `crypto-cezar-kod` | finding | F0463, F0011 | Reference uses Unicode isalpha where the prompt names ASCII ranges. Own accented-letter fixture distinguishes it; executable tests only cover ASCII. No candidate execution. |
| `crypto-vigenere-kod` | finding | F0463, F0011 | Same Unicode-letter issue also advances the key on an out-of-alphabet character. Current tests only cover ASCII letters plus punctuation, so cannot observe it. |
| `crypto-mod-inv-kod` | finding | F0011 | Declared restriction on built-in inverse is not represented in the observed tests. Distinguish general Python grader restriction enforcement already covered by older report from a new numerical correctness issue. |
| `crypto-sha256-hmac-kod` | finding | F0011 | Reference calls requested standard APIs. Two exact vectors and one length check cover function values but not choice of implementation/library; no new graded claim without isolating from prior shared fixture findings. |
| `crypto-h-ten-sam-klucz` | no_specific_issue_found |  | Separation of keys by role is sound; signature binds possession of a key, not verified identity without a trust binding. Rubric omits encryption/decryption semantics despite asking for both operations. |
| `crypto-h-sol-unikalna` | no_specific_issue_found |  | The outcome does not identify shared salt or fast hashing as historical facts; unique salts coexist with weak passwords or weak cost. Compare the reference's two categorical diagnoses with documented password hashing guidance. |
| `crypto-h-losowosc-klucza` | no_specific_issue_found |  | Deterministic DRBG and ordinary PRNG may both be deterministic; the unpredictability and proper seeding distinctions matter. A blanket random-draw rule for every nonce is overbroad: uniqueness can follow a compliant counter construction. |
| `crypto-v-tryb-operacji` | no_specific_issue_found |  | Confidentiality modes alone do not authenticate messages; recommending AEAD is valid. Unique nonce need not be random if the mode/profile permits deterministic generation; avoid exploit detail or execution. |
| `crypto-v-wymiana-klucza` | no_specific_issue_found |  | Identity verification must bind the peer and exchanged key/transcript; a certificate existing by itself is insufficient. Reference broadly includes identity verification; no stronger issue from reading a single phrase alone. |
| `crypto-v-podpis-a-hash` | no_specific_issue_found |  | Do not equate standardized signatures with private-key encryption. Reference allows an unspecified PKCS#1 option; prefer explicit vetted schemes and trust binding; focus on defensive distinctions, no forgery examples. |
| `crypto-u-zarzadzanie-kluczami` | no_specific_issue_found |  | Envelope encryption and versioned rotation appropriate. Rotating wrapping keys does not always require reencrypting all underlying data; distinguish rewrapping versus rotating data keys. Check that the grader accepts a scoped migration. |
| `crypto-u-porownanie-stale` | no_specific_issue_found |  | Recommend vetted comparator, fixed expected type/length and standard authenticated processing. Pure source loops alone do not guarantee timing properties. No timing measurement, extraction design or attack demonstration. |
| `crypto-u-para-kluczy-aplikacji` | no_specific_issue_found |  | Purpose/privilege partition and version metadata align with preventing global blast radius; one shared KMS root does not necessarily mean one data key. No specific issue claimed unless score evidence adds one. |
| `crypto-v-hash-do-hasel` | no_specific_issue_found |  | Fast integrity fingerprinting and deliberate verification cost differ. Phrase “prefiksem przepustowości” is unclear; a plain hash also needs a trusted expected digest for adversarial integrity. No cracking workflow. |
| `crypto-u-bezpieczne-losowanie-protokolu` | no_specific_issue_found |  | Freshness must be authenticated and recorded consistently; time windows alone allow duplicates within the window. Reference includes session/replay state; assess only protective semantics without replay probes. |
| `crypto-v-iv-wielokrotny` | finding | F0464 | Compare same key as well as IV when discussing equality of first CBC blocks. XOR cancellation after a nonlinear block cipher does not follow from cancellation inside the input. Defense-only algebraic correction. |
| `crypto-u-hash-a-mac` | no_specific_issue_found |  | Do not generalize length-extension exposure to all hash functions or all SHA-2 digest variants. Use standardized MAC; an unqualified SHA-3 hash is not itself a MAC. No attack procedure or reproducer. |
| `kryptografia-h-nonce-raz-uzyty` | no_specific_issue_found |  | Nonce reuse invalidates GCM guarantees. CBC supplies no built-in integrity guarantee, so cannot say reuse preserves an existing integrity promise. It is enough to document the misuse risk and nonce uniqueness, without attack steps. |
| `ts-generics` | no_specific_issue_found |  | Reference bags values under string-converted keys, potentially conflating different original values. Plain object inherits property names; keep evidence to harmless inherited-key collision, no prototype mutation. Regex does not prove groupBy behavior. |
| `ts-union-narrowing` | finding | F0465 | The exhaustive never pattern is valid, but the evaluator measures branches and mathematical words, not correct numeric expression for each variant. |
| `ts-utility-types` | finding | F0466 | UserPatch must omit both id and createdAt. The any-group is met by User or even UserPatch, so wrong Omit sets can still score fully. |
| `ts-async-error` | finding | F0467 | Status in thrown error and parsing successful JSON are separate required behaviors, but regex allows either token. Mock/structural examination only; never fetch a URL with a submission. |
| `ts-hooks` | finding | F0468 | Reference treats a generic function-valued state as React initializer/updater rather than plain value. Regex does not establish cleanup timing or stable dependency semantics. |
| `ts-strict-null` | finding | F0469 | Equivalent optional parameter name may lose several lexical groups. Forbidden rule covers only name followed by bang and property dot, not all non-null assertions. Separate correct greeting semantics from spelling. |
| `ts-type-guard` | finding | F0470 | Array.isArray and every do not check the predicate's truth direction; callback can test another type and remain a legal declared predicate. Reference every skips holes; don't equate missing properties with actual non-string elements without scoping. |
| `ts-h-type-guard` | no_specific_issue_found |  | Correct union narrowing and predicate explanation; duplicate narrowing groups let one keyword check two requested conceptual pieces. Distinguish type checks from run-time guarantees. |
| `ts-v-any-unknown` | no_specific_issue_found |  | Unknown allows operations safe across all possible values; assertion is not runtime validation. Reference wording “nothing” overbroad; inspect grade penalty separately from teaching simplification. |
| `ts-u-generyki` | finding | F0472 | first([]) returns undefined at runtime. Explicit generic annotation doesn't change that, even if returned type is string under normal indexed access. noUncheckedIndexedAccess can reject the original implementation. |
| `ts-h-satisfies` | no_specific_issue_found |  | With a broad string index signature this validates values, not the required set of named keys. Use a narrow named-key contract with as const and satisfies; normal notation can lose points. |
| `ts-v-rozpoznanie-unii-funkcja` | finding | F0473 | Checking only argument type cannot tell which callable variant is present; retrieve a discriminated callable or implement a real dual-signature function. Do not assert an arbitrary existing union is an intersection. |
| `ts-u-strukturalne-rownanie` | no_specific_issue_found |  | Private and protected members require compatible declaration origins. Presenting inheritance as always necessary for a mock ignores extracting an interface with only the public capabilities. |
| `ts-h-readonly-tablica` | no_specific_issue_found |  | Readonly array type only controls mutations through the view; spread copies the array but not element objects. Correct explanation need not add an unrequested copying strategy. |
| `ts-h-wyczerpujaca-unia` | finding | F0471 | Exhaustiveness also works by explicit if guards ending in a never check. Rubric's mandatory spellings hard-code switch/default despite the prompt asking for a technique rather than syntax. |
| `ts-v-infer-warunkowy` | no_specific_issue_found |  | Reference conditional types generally fit the requested distribution. Overloaded input inference uses last signature, not overload resolution, but no overload requirement is stated. |
| `ts-v-typ-znacznikowy` | finding | F0475 | A branded string is assignable to string, though plain string does not satisfy brand constraints. Two brands can be distinct; erased brand does not validate input. |
| `ts-u-deep-readonly` | finding | F0474 | Reference's selected mutable tuple branch returns widened ReadonlyArray and admits the exact failure. Homomorphic mapped tuples preserve tuple shape; limit replacement to supported data types. |
| `ts-u-wariancja-tablic` | no_specific_issue_found |  | Readonly boundary addresses unsafe writes through that view. The strictFunctionTypes analogy and generics aren't required to describe this fix, and neither makes mutable array indexing invariant. |
| `ts-v-never-wyczerpanie` | no_specific_issue_found |  | Discriminated tagged-union exhaustiveness with a never check is not intrinsically dependent on strictNullChecks. Check compiler or explicitly scoped docs before generalizing across versions/configs. |
| `ts-u-wariancja-funkcji` | finding | F0476 | In strictFunctionTypes, method syntax exception does not cover an interface property whose type is a function expression; reference conflates these before recommending properties. |
| `typescript-h-readonly-a-stale` | no_specific_issue_found |  | Readonly fields vs readonly array view is correct; ReadOnlyArray is a case-sensitive misspelling of ReadonlyArray. Mutable aliases remain possible unless separate copy/freeze design chosen. |
| `pbi-podstawy` | finding | F0516 | Reference names Import/DirectQuery and tradeoffs but never chooses for large historical data, and literal every click queries source is too absolute. must_have checks names and shared generic cues, not choice or two separate tradeoffs; proposed missing requirement. |
| `pbi-model-gwiazda` | finding | F0517 | Reference star schema, one dimension to many facts and single direction outward are aligned. must_have cardinality group also accepts direction alone and never binds arrow; proposed reversed edge with same vocabulary. |
| `pbi-pulapka-dax-filtr` | finding | F0518 | Reference CALCULATE+ALL(fakt) can represent grand total; DIVIDE handles zero/blank and raw self-division isn't always 100%. must_have accepts ALLSELECTED as interchangeable without defining grand versus selected total; proposed semantic controls. |
| `pbi-h-metryka-nie-liczy` | finding | F0519 | Reference contrasts refresh-time column and query-time measure accurately, but SUMX doesn't supply a missing visual row filter. must_have explicitly rewards iterator terms over missing relationship/context diagnostics; proposed disconnected dimension example. |
| `pbi-h-relacja-nieaktywna` | no_specific_issue_found |  | Reference carries filters along active paths, inactive relationship may be invoked per measure; role-playing dimensions are clearer than vague single shared date when both dates must filter at once. must_have accepts activation paraphrase; alternative-design caveat only. |
| `pbi-h-odswiezanie-danych` | no_specific_issue_found |  | Reference shows refresh history, credentials, gateway and schedule; scope those to Import/source topology, not every report. must_have hits these topics without testing diagnosis order or differentiating refresh/view/source; no standalone defect demonstrated. |
| `pbi-v-kontekst-filtru` | finding | F0520 | Reference falsely makes explicit CALCULATE predicates always intersect outer filters; same-column defaults overwrite unless KEEPFILTERS. must_have asks for removal and invariant result rather than desired semantics; proposed two-category conditional proof. |
| `pbi-v-wydajnosc-mode` | no_specific_issue_found |  | Reference trimming high-cardinality columns, aggregation and incremental refresh useful; refresh window can also include edited rows, not just new. must_have asks shared vocabulary, not distinct three optimizations or measured tradeoff; no separate proposal. |
| `pbi-v-bezpieczenstwo-wierszy` | finding | F0521 | Defensive reference needs Viewer vs elevated workspace role scope, model filter propagation (not one rule per table), and optional dynamic mappings rather than mandatory. must_have gives generic role/identity/table/testing, not required access semantics; source-only defensive correction, no attack fixture. |
| `pbi-u-model-dla-wielu-odbiorcow` | no_specific_issue_found |  | Reference common semantic definitions, owner, regression checks and real local-versus-central tension. must_have's five groups can be met by topics without enforcing coherent architecture or acknowledging valid domain-specific definitions; no bounded defect retained. |
| `pbi-h-kolumna-obliczana` | finding | F0522 | Reference conflates ordinary filter direction with RELATED lookup from many to one and bars legitimate stable child aggregation in calculated columns. must_have accepts related/lookup without modeling direction; proposed proof with single-direction star. |
| `pbi-h-tabela-kalendarza` | finding | F0523 | Reference unconditionally requires marked date table, but marking depends on time-intelligence variant and model; duplicate date key disqualifies date table, not a universal row-multiplication result. must_have accepts non-marking cues and doesn't require validity; proposed conventional scope correction. |
| `pbi-u-model-pod-rozwoj` | no_specific_issue_found |  | Reference naming/catalog/versioning/regressions and controlled pruning are apt; pruning requires impact/deprecation checks, not only usage counts. must_have covers five categories but ignores rollback/dependencies; no concrete contradiction retained. |
| `pbi-u-dane-w-czasie-rzeczywistym` | no_specific_issue_found |  | Reference mixes legacy streaming with general real-time delivery and describes all streaming as history-free; push modes can retain data and freshness depends on refresh mechanism. must_have only needs a single mode cue despite being plural; scoped vendor-backed reference correction. |
| `pbi-v-dax-ignorowanie-filtru` | no_specific_issue_found |  | Reference's selective removal is right when category alone should be ignored, but clear its filter at its actual origin, leaving intended group/date scope. must_have accepts all/removal without binding affected filter; co-reviewed with pbi-pulapka-dax-filtr. |
| `pbi-v-relacja-wiele-do-wielu` | finding | F0524 | Reference conflates propagation in a semantic relationship with SQL join row multiplication; grouped totals can overlap without multiplying fact rows in a cell. must_have presses duplication claim; proposed bounded bridge/fact proof. |
| `pbi-v-filtry-strony` | no_specific_issue_found |  | Reference separates report/page/visual scope and interactions; must_have first group accepts a single scope and no filter-binding, while documentation/grouping vocabulary is not a test. No separate replay submitted. |
| `pbi-u-dostep-i-udostepnianie` | no_specific_issue_found |  | Defensive reference should distinguish permissioned links from exposure/public publishing and exports according to role, permission and tenant policy; blanket bypass assertion is overbroad. must_have checks sharing/roles/review/security topics but no enforcement; caveat, no exposure fixture. |
| `powerbi-v-relacja-nieaktywna` | finding | F0525 | Reference assumes an inactive link is most likely despite a scenario explainable solely by single-direction active filtering. must_have separately requires inactive and activation cues even when changing measure/model scope is the right answer; proposed active-only scenario. |
| `powerbi-u-context-transition` | finding | F0526 | Prompt explicitly says measure; reference explains calculated column and overstates manual CALCULATE/key requirement (automatic transition for model measure in row context). must_have encourages both contexts without binding to artifact; proposed nested context proof. |
| `cpp-hello-str` | finding | F0527 | Reference creates std::string and streams it; native requires success and matching normalized output prefix, accepts non-error suffix lines and cannot require either construct; grouped source-only observable-output gap. |
| `cpp-vector-suma` | finding | F0527 | Reference int vector 1..5 and range-for produce Suma: 15; native stdout-only post-compile cannot see range-for/vector or arithmetic; grouped static-only gap. |
| `cpp-klasa-prostokat` | finding | F0527 | Reference class, fields, const area and 4x5 are aligned; native sees only Pole: 20 and successful run, not named class/method/const; grouped static-only gap. |
| `cpp-sort-lambda` | finding | F0527 | Reference comparator a>b orders correctly, prints the specified sorted series; native cannot distinguish sorting via std::sort/lambda from other algorithms; grouped static-only gap. |
| `cpp-unique-ptr` | finding | F0527 | Reference performs make_unique then move (no moved-from dereference); backslash-newline is spliced in the frozen sample and is not itself a C++17 error. Native only sees matching lines, not ownership; grouped static-only gap. |
| `cpp-mapa-czestosc` | finding | F0527 | Reference frequency loop with ordered map produces a=2/b=1; native observes output not std::map/counting. Frozen trailing line splices are legal; grouped static-only gap. |
| `cpp-pulapka-wektor-referencja` | finding | F0527 | Reference by-value copy vs by-reference mutation yields sizes 1 then 2; native checks neither signature nor inserted 99, only output; grouped static-only gap. |
| `u-top-cpp-bigint-suma` | finding | F0527 | Reference repeated decimal carry doubling and 1366; stdout-only native has no forbid list for floats/bigint and no check for 1000-step algorithm. Grouped static-only gap with independently calculated expected number. |
| `cpp-v-wyciek-przy-wyjatku` | no_specific_issue_found |  | Reference RAII member owners unwind for ordinary non-delegating incomplete construction; already-complete subobjects are destroyed, raw pointer itself is not ownership. must_have covers the distinction superficially; premise consistent with scope. |
| `cpp-h-brak-wirtualnego-destruktora` | finding | F0528 | Reference both labels UB and guarantees base-only destructor and storage deallocation; these aren't promised by standard default-delete case. must_have rewards skipped destructor/resource story; defensive paired reference correction with cpp-h-wirtualny-destruktor. |
| `cpp-v-uniewaznienie-iteratora` | finding | F0529 | Reference recommended forward returned iterator/erase-remove is sound; old iterator is invalid, not guaranteed to point at another element, and reverse iterators require handling their base. must_have incentivizes concrete skipping explanation even when old iterator use is unsupported; defensive static correction. |
| `cpp-u-gwarancja-wyjatkowa-kontenera` | finding | F0530 | Reference has good staged-copy/no-throw commit for copyable types but conflates unavailable copy with guaranteed nonthrowing move. must_have accepts move_if_noexcept cue absent needed type/operation constraints; proposed defensive proof. |
| `cpp-h-obciecie-obiektu` | finding | F0531 | Reference correctly says separate base object and uses reference alternative, but virtual selects dynamic type of sliced parameter (which is base) and original derived object retains normal destruction. must_have accepts vtable/static/dynamic mentions interchangeably; proposed narrower correction. |
| `cpp-v-kolejnosc-inicjalizacji-pol` | finding | F0532 | Reference eventually admits displayed declaration/list match, so symptom is unsupported, then explores a different program; must_have demands an uninitialized-value or related cue and warning terms. Proposed exact as-written contradiction without running unsafe variant. |
| `cpp-u-move-i-kolejnosc-oceny` | finding | F0533 | Reference explains cast but implicitly requires consuming by-value f parameter and assumes moved-from empty. must_have also equates unspecified with UB vocabulary; proposed signature-qualified C++17 proof, no UB. |
| `cpp-h-referencja-do-obiektu-tymczasowego` | finding | F0534 | Reference wrongly generalizes lifetime to semicolon and prompt conflates literal conversion with persistent string; C++17 return/reference exception vs local lifetime, and C++26 changes validity. must_have awards same lifetime cues without matching contexts; defensive proof only. |
| `cpp-v-const-i-wskaznik-do-elementu` | no_specific_issue_found |  | Reference distinguishes const access from mutation through another alias and notes invalidation only when reallocated; reserve/indices require usage bounds. must_have checks broad invalidity/stability words but reference core sound under nonconcurrent nonempty preconditions; no probe. |
| `cpp-u-wyjatek-w-destruktorze` | finding | F0535 | Reference says destructors default noexcept yet implies plain destruction is always catchable without active exception. must_have wants unwinding/catch but not the two distinct terminate conditions; proposed defensive scope proof. |
| `cpp-v-nrvo-a-move` | no_specific_issue_found |  | For the repository's C++17 target conventional named-local explanation holds; copy elision not always guaranteed or needed to eliminate work and deleted move differs from no move candidate. must_have matches NRVO/move/copy/local terms; no newer mode claim. |
| `cpp-u-shared-ptr-cycle` | finding | F0536 | Prompt says object destroyed where external owner is dropped. Reference weak non-owning edge fixes, but destructor of an object trapped in cycle cannot itself be the recovery path; use explicit teardown while reachable or outside owner. must_have rewards four themes; proposed literal contradiction correction. |
| `cpp-h-wirtualny-destruktor` | finding | F0528 | Reference again implies base-only destructor/leak, final on derived is not a fix; virtual call dispatch during base destruction excludes more-derived override. must_have rewards predicted skipped destructor; grouped defensive reference finding. |
| `wcf-kontrakt` | finding | F0537 | Reference demonstrates both attribute roles with addition method. Effective _z_bramka_odmowy→must_have requires near-literal prose/code/name/type signature; proposed equivalent parameterless contract as inert text. |
| `wcf-bindingi` | finding | F0538 | Reference bindings broadly recognizable, but only-internal/fastest unconditional TCP and generic weak-security reading are overbroad. Effective refusal-wrapped must_have requires three full reference fragments, not actual tradeoffs; proposed defensive paraphrase. |
| `wcf-pulapka-timeout` | finding | F0539 | Reference falsely conflates client Send/OperationTimeout with ReceiveTimeout and both at a minute; effective refusal-wrapped must_have literally asks for erroneous pair. Proposed primary-backed correct client-operation explanation. |
| `wcf-h-kontrakt-wersja` | no_specific_issue_found |  | Reference acknowledges additive wire-compatible operations when existing contract stable; incompatible changes need separately deployed/versioned contract. must_have checks release terms, not stable existing wire identities/actions; caveat rather than categorical finding. |
| `wcf-h-serializacja-typy` | finding | F0540 | Reference mentions attributes/accessors, but private attributed members can serialize; defaults omitted only when configured or under other specific serializer rules. must_have cannot distinguish inferred vs opt-in contracts; grouped with message-contract reference caveat. |
| `wcf-h-wyjatki-na-kliencie` | no_specific_issue_found |  | Reference correctly favors sanitized typed public faults and server-side correlation logs, no internal detail in production. must_have won't verify sanitization/correct distinction, but defensive advice stands; no probe. |
| `wcf-v-wydajnosc-sesja` | no_specific_issue_found |  | Reference assumes connection/session/auth created per call though prompt only says repeated calls; even reused channel pays per-call overhead. must_have requires reuse/batch/parallel irrespective of measured bottleneck; diagnostic lead only. |
| `wcf-v-binding-dobor` | finding | F0541 | Reference incorrectly identifies TCP as intrinsically nonroutable and assumes external inaccessible endpoint reveals cause. must_have keys transport/network/security/proxy but no diagnosis; defensive documentation correction, no endpoint recipe. |
| `wcf-v-instancja-stan` | no_specific_issue_found |  | Reference recognizes PerCall/PerSession/Single, but PerSession depends on a sessionful channel and Single concurrency settings affect locking need; durability requires durable store, not ordinary cache. must_have checks 4 broad concepts; caveat. |
| `wcf-u-utrzymanie-uslugi` | no_specific_issue_found |  | Reference versioned compatible contracts, adapters/telemetry and migration difficulties meet prompt. must_have only enforces topic stems and not tradeoff reasoning; generic caveat, no separate counterexample. |
| `wcf-u-diagnostyka-rozproszona` | no_specific_issue_found |  | Reference correlation propagation, duration, shared format and sampling good; trace/span context with parent/child spans provides more than log correlation alone. must_have accepts time and cost words without tracing structure; no separate defect. |
| `wcf-v-kolejka-niezawodna` | finding | F0542 | Reference generalizes at-least-once/duplicates without distinguishing WCF reliable session vs durable queues or conditional ExactlyOnce feature. must_have rewards duplicate/idempotency but not scope; proposed source-backed documentation correction. |
| `wcf-u-wydzielenie-granic` | no_specific_issue_found |  | Reference modularize then extract by business ownership/contract, data ownership transition and before/after measures satisfy broad prompt. must_have merges repeated stems across groups and doesn't enforce concrete KPI baselines; not a separate proposal. |
| `wcf-u-uwierzytelnianie-i-uprawnienia` | no_specific_issue_found |  | Reference separates authenticated identity and server-side operation+resource authorization, least privilege and audit; must_have can't validate enforcement order or secure defaults. Defensive review only, no access-control probes. |
| `wcf-v-maxrozmiar-wiadomosci` | no_specific_issue_found |  | Reference lists layered independent quotas and warns against unbounded increases, but only the receiver's relevant limits need tuning (request vs response), and host/buffering/serializer differ by config. must_have rewards everyone/all-together phrasing; defensive caveat, no load fixtures. |
| `wcf-u-wyjatek-a-fault` | no_specific_issue_found |  | Reference mapped contracted fault and separate transport failure are sound; unhandled errors depend on transport/channel state. must_have catch group is word-specific but no exact safe mismatch separately proposed; defensive only. |
| `wcf-h-kontrakt-wiadomosci` | no_specific_issue_found |  | Prompt refers to data serialization, not MessageContract. Reference correctly distinguishes explicit private DataMember and inference; tighten that it may appear in generated contract/proxy regardless of server access modifier. must_have asks public/property cue despite private attributes being sufficient; paired documentation clarification. |
| `json-jsonpath` | finding | F0477 | Reference filter works with equality; rubric also admits single equals and misses bracketed status/sku alternative legal in RFC 9535. Need exact paired expression controls rather than evaluating arbitrary queries. |
| `json-transform` | finding | F0011 | Reference includes refunded orders as requested by “all.” Single fixture is limited; task is already in legacy shared grading scope. No new execution finding inferred. |
| `json-merge-patch` | finding | F0011 | Reference roots of all JSON types follow standardized replacement; all tests use object patch at root and skip top-level null/scalar/array. Distinguish precise root-type gap from legacy shared grading issue. |
| `yaml-safe-load` | finding | F0486 | Current required PyYAML 6 needs an explicit Loader argument to load; frozen reference omits FullLoader distinction and resource limits. Defensive-only discussion and small normal YAML fixtures if needed. |
| `json-h-null-vs-brak` | no_specific_issue_found |  | Python .get returns None in both, but the wire states remain distinct. Keywords may grant points to an answer reversing operations; exact lexical replay required before claiming. |
| `json-v-merge-patch-tablica` | finding | F0478 | Reference resulting object and whole array replacement correct. Grader looks for field/keywords but doesn't necessarily verify exact document; compare an ordinary wrong resulting object. |
| `json-u-jsonpath` | finding | F0479 | JSONPath is standardized (RFC 9535), and object member order is not defined. Descendant wildcard doesn't include the root itself. Reference's general traversal cost claim cannot establish implementation time. |
| `json-h-pointer` | no_specific_issue_found |  | Reference's encoding order is correct; decoding uses reverse sequence to avoid double transformation. Exact outputs and each of name escapes should be separately bound. |
| `json-v-merge-patch-null` | finding | F0481 | The all-null-removes statement only holds for object members in a patch object. Top-level null replaces the target; null inside an atomically replaced array stays null. Provided concrete result is fine. |
| `json-u-jsonl-stream` | no_specific_issue_found |  | Raw in-string tab is invalid; escaped tab is valid; JSON Lines permits non-object JSON values. A line iterator isn't bounded against arbitrary oversized lines without a stated size cap. |
| `json-h-duplikaty-kluczy` | finding | F0480 | RFC warns duplicates are non-interoperable; last wins is typical, not universal. Requiring both named parsers penalizes a complete general answer without asked-for examples. |
| `json-h-precyzja-liczb` | no_specific_issue_found |  | Answer assumes binary64 nearest rounding; “floating point” alone doesn't fix representation or precision. String ID workaround is complete alone; grader separately awards naming arbitrary precision types. |
| `json-v-schema-warunkowy` | no_specific_issue_found |  | If bounds only property content but doesn't require discriminator presence, a missing discriminator can wrongly activate then. Reference says describe the condition without concrete required in if; treat nuance and exact answer separately. |
| `json-v-jcs-kanoniczny` | finding | F0482 | JCS preserves input Unicode strings without NFC normalization; member ordering is raw UTF-16 code units, not arbitrary lexicographic order. Need an independent harmless string witness, no digest identity claims. |
| `json-u-schema-rekurencja` | no_specific_issue_found |  | Schema references may be cyclic; a serialized JSON document is a tree, not a cyclic in-memory object graph. Differentiate recursion depth/size from cycles in extended representations. |
| `json-u-diff-patch` | finding | F0483 | JSON Patch test guards a condition; an op list is not automatically invertible because replaced/deleted prior values may be lost. Forward reconstruction and rollback are distinct requirements. |
| `json-v-duze-liczby` | finding | F0484 | Some integers above 2^53 remain exactly representable, but contiguous interoperable exactness ends earlier. Not every 64-bit ID exceeds the boundary; separate server serialization and client parse precision. |
| `json-u-liczba-a-lancuch` | finding | F0485 | Rejecting a string that meets an explicit union schema is not correct just because server implementation expects the other branch. Check facets and business validation before asserting endpoint noncompliance. |
| `json-h-null-a-brak-klucza` | no_specific_issue_found |  | Wire distinction is structural; null vs absent meaning must be specified by application, not inferred as producer intent. Presence flag or sentinel can preserve both. |
| `rest-openapi` | finding | F0487 | Frozen 201 response has no Location header; OpenAPI regex checks fragments rather than paths/response/header binding and ignores status filter specifics. |
| `rest-status-codes` | finding | F0488 | HTTP 422 means syntactically correct content, not malformed JSON. Current regex allows 422 for both missing field and invalid syntax, and only checks token order. |
| `rest-idempotencja` | finding | F0489 | PATCH is not defined as idempotent in general, though a specific patch can be idempotent. Reference binary “tak” uses a particular merge assumption absent from the base classification. |
| `rest-paginacja` | finding | F0490 | Reference keyset design coherent with stable total ordering, but grader omits required query-parameter names. Snapshot semantics not implied by cursor; limit claims to stable distinct sort keys. |
| `rest-webhook-retry` | no_specific_issue_found |  | Bounded retry cannot guarantee delivery through arbitrary outage. Require durable replayable state and state liveness assumptions; defensive deduplication/authentication only. |
| `rest-h-idempotencja` | no_specific_issue_found |  | Safe semantics describe what user requests, not all server side effects such as logging. Task restricts five methods; reference lists extras and rubric does not directly check GET answer in all phrasings. |
| `rest-v-412` | no_specific_issue_found |  | A failed If-Match normally triggers 412; 409 represents separate application conflict, not arbitrary replacement for mandated precondition handling. Condition-matching GET cache semantics need method scope. |
| `rest-u-paginacja-kursor` | no_specific_issue_found |  | Exclusive cursor should start after, not at, the last returned item. Stable unique ordering and relevant mutation assumptions needed; the shown offset shift repeats precisely the twentieth item. |
| `rest-h-idempotencja-patch` | no_specific_issue_found |  | Durable keyed response/result reservation can prevent duplicate effect. Once all evidence is lost, server cannot diagnose same-key conflict without other state, so 409 is not a fallback guarantee. |
| `rest-v-etag-slaby` | finding | F0491 | Weak tag cannot satisfy mandatory strong If-Match comparison on a compliant server; categorical silent overwrite claim is misplaced. Strong coded/identity tag variants and content negotiation need consistency. |
| `rest-u-rate-limit-budzet` | no_specific_issue_found |  | Observed bursts do not identify token bucket vs window vs other algorithms. Correct distributed limiter can explain concurrent client usage without naming token bucket. |
| `rest-h-cache-control` | no_specific_issue_found |  | max-age determines freshness, not permitted storage duration. no-cache forces validation before reuse except specified qualifier/scope; not by itself the cause of stale data. |
| `rest-h-wersjonowanie` | no_specific_issue_found |  | Distinguish Accept-based negotiation of response version from Content-Type declaring representation format. For header-versioned responses consider Vary and staged deprecation. |
| `rest-v-201-202` | finding | F0492 | 202 means accepted, not completed. Status monitor useful, but Location is an API convention here, not an HTTP requirement; rubric also demands synchronous 201 despite asynchronous-only question. |
| `rest-v-problem-details` | no_specific_issue_found |  | RFC 9457 supports problem-specific extensions; errors schema is a chosen extension, not one fixed universal field layout. Status selection depends on intended distinction. |
| `rest-u-outbox` | finding | F0493 | Atomicity is database state and durable publication intent, not broker publish. Duplicate handling and lag are valid; list of alternative distributed patterns was not requested. |
| `rest-u-narzut-transportu` | finding | F0494 | HTTP/2 multiplexing mitigates HTTP-level blocking, not TCP packet-loss head-of-line blocking. Avoid unconditional “no queue” claim; flow control and shared transport still matter. |
| `rest-v-429-retry-after` | no_specific_issue_found |  | Retry-After accepts absolute HTTP date or delta seconds. Bounded retry with idempotency/safe operation constraints important; 429 doesn't universally require header if absent. |
| `rest-u-idempotencja-put` | no_specific_issue_found |  | Resource URI and atomic create-or-replace can implement identical-request semantics. Idempotency is intended effect, not requirement to return same status or deduplicate every server log entry. |
| `rest-h-kod-204-a-200` | finding | F0495 | 200 with explicitly zero-length body can be valid HTTP. 204 is appropriate for no representation; client behavior depends on advertised/framed content and contract. Repeated DELETE need not return same code. |

## Verification and limits

- All assigned prompts, references and effective graders were inspected. No-specific-issue does not prove absence of a defect.
- Replay answers are references or human-authored controls, not model samples. C# no-compile and TypeScript regex scores do not prove compilation or runtime behavior.
- Fourteen executable task references are explicitly excluded from static scoring. Native C++ findings are source-only. No candidate programs, unsafe examples, live protocol probes, credential operations or model inference ran.
- Primary documents and bounded derivations support scoped conclusions only. Product- and version-dependent claims are not cross-platform or production validations. The focused suite is not the full test suite.
- Raw scores strictly below 2/3 count as zero; scores at or above 2/3 retain their partial credit. Exact inputs and exact raw and effective values are preserved in the JSON ledger.

Exact frozen inputs, witnesses, and replay files: `task-assessment-evidence/shard-10-support/`.

## Sources

[1] IETF RFC 8017: PKCS #1 v2.2. https://www.rfc-editor.org/rfc/rfc8017.html
[2] React: useState. https://react.dev/reference/react/useState
[3] TypeScript: noUncheckedIndexedAccess. https://www.typescriptlang.org/tsconfig/noUncheckedIndexedAccess.html
[4] TypeScript 3.4 release notes: readonly tuples and arrays. https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-4.html
[5] TypeScript 2.6 release notes: strict function types. https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-6.html
[6] IETF RFC 9535: JSONPath. https://www.rfc-editor.org/rfc/rfc9535.html
[7] IETF RFC 8259: JSON. https://www.rfc-editor.org/rfc/rfc8259.html
[8] IETF RFC 7396: JSON Merge Patch. https://www.rfc-editor.org/rfc/rfc7396.html
[9] IETF RFC 8785: JSON Canonicalization Scheme. https://www.rfc-editor.org/rfc/rfc8785.html
[10] IETF RFC 6902: JSON Patch. https://www.rfc-editor.org/rfc/rfc6902.html
[11] JSON Schema: type-specific keywords. https://json-schema.org/understanding-json-schema/reference/type
[12] PyYAML 6.0.3: loader API source. https://raw.githubusercontent.com/yaml/pyyaml/6.0.3/lib/yaml/__init__.py
[13] IETF RFC 9110: HTTP Semantics. https://www.rfc-editor.org/rfc/rfc9110.html
[14] IETF RFC 5789: PATCH Method for HTTP. https://www.rfc-editor.org/rfc/rfc5789.html
[15] IETF RFC 9113: HTTP/2. https://www.rfc-editor.org/rfc/rfc9113.html
[16] HttpClient.GetStringAsync Method. https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclient.getstringasync?view=net-11.0
[17] IEquatable<T> Interface. https://learn.microsoft.com/en-us/dotnet/api/system.iequatable-1?view=net-11.0
[18] Eager Loading of Related Data. https://learn.microsoft.com/en-us/ef/core/querying/related-data/eager
[19] StringBuilder.AppendJoin Method. https://learn.microsoft.com/en-us/dotnet/api/system.text.stringbuilder.appendjoin?view=net-11.0
[20] Patterns (C# reference). https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/patterns
[21] Options pattern in .NET. https://learn.microsoft.com/en-us/dotnet/core/extensions/options
[22] IHttpClientFactory with .NET. https://learn.microsoft.com/en-us/dotnet/core/extensions/httpclient-factory
[23] The lock statement. https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/lock
[24] Method parameters and modifiers. https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/method-parameters
[25] Compiler Error CS0549. https://learn.microsoft.com/en-us/dotnet/csharp/misc/cs0549
[26] Implement a Dispose method. https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/implementing-dispose
[27] Create web APIs with ASP.NET Core. https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-11.0
[28] ASP.NET Core Middleware. https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/?view=aspnetcore-11.0
[29] HttpResponse.OnStarting Method. https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.http.httpresponse.onstarting?view=aspnetcore-11.0
[30] Model Binding in ASP.NET Core. https://learn.microsoft.com/en-us/aspnet/core/mvc/models/model-binding?view=aspnetcore-11.0
[31] EF Core tools reference (.NET CLI). https://learn.microsoft.com/en-us/ef/core/cli/dotnet
[32] List<T>.Item Property. https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1.item?view=net-11.0
[33] .NET Runtime v8.0.0 LINQ Where.SpeedOpt.cs. https://raw.githubusercontent.com/dotnet/runtime/v8.0.0/src/libraries/System.Linq/src/System/Linq/Where.SpeedOpt.cs
[34] Character encoding in .NET. https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding-introduction
[35] Records (C# reference). https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records
[36] DirectQuery in Power BI. https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-directquery-about
[37] Understand model relationships in Power BI Desktop. https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand
[38] CALCULATE. https://learn.microsoft.com/en-us/dax/calculate-function-dax
[39] ALLSELECTED. https://learn.microsoft.com/en-us/dax/allselected-function-dax
[40] REMOVEFILTERS. https://learn.microsoft.com/en-us/dax/removefilters-function-dax
[41] Use calculation options in Power BI Desktop. https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculations-options
[42] Row-level security (RLS) with Power BI. https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security
[43] RELATED. https://learn.microsoft.com/en-us/dax/related-function-dax
[44] Design guidance for date tables in Power BI Desktop. https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables
[45] Many-to-many relationship guidance. https://learn.microsoft.com/en-us/power-bi/guidance/relationships-many-to-many
[46] Active vs inactive relationship guidance. https://learn.microsoft.com/en-us/power-bi/guidance/relationships-active-inactive
[47] ISO C++ working draft N4659 — Expressions. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/expressions.tex
[48] ISO C++ working draft N4659 — Special member functions. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/special.tex
[49] ISO C++ working draft N4659 — Containers. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/containers.tex
[50] ISO C++ working draft N4659 — General utilities. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/utilities.tex
[51] ISO C++ working draft N4659 — Library introduction. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/lib-intro.tex
[52] ISO C++ working draft N4659 — Exception handling. https://raw.githubusercontent.com/cplusplus/draft/n4659/source/exceptions.tex
[53] Designing Service Contracts. https://learn.microsoft.com/en-us/dotnet/framework/wcf/designing-service-contracts
[54] <basicHttpBinding>. https://learn.microsoft.com/en-us/dotnet/framework/configure-apps/file-schema/wcf/basichttpbinding
[55] System-Provided Bindings. https://learn.microsoft.com/en-us/dotnet/framework/wcf/system-provided-bindings
[56] <wsHttpBinding>. https://learn.microsoft.com/en-us/dotnet/framework/configure-apps/file-schema/wcf/wshttpbinding
[57] <netTcpBinding>. https://learn.microsoft.com/en-us/dotnet/framework/configure-apps/file-schema/wcf/nettcpbinding
[58] Configuring Timeout Values on a Binding. https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/configuring-timeout-values-on-a-binding
[59] Using Data Contracts. https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/using-data-contracts
[60] Queues Overview. https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/queues-overview
[61] Queuing in WCF. https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/queuing-in-wcf
