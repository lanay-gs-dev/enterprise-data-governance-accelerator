# AI evaluation methodology

## Deterministic baseline

Default term drafts come from `TERMS` plus classification/CDE policy evidence. Recommendations use capability gaps, fixed business-value weights and effort assumptions. These outputs are labeled deterministic, not LLM-generated. Baseline tests cover sensitive-field policy, model downgrade rejection and no raw values in model requests.

## Optional real model adapter

`Provider` is the interface; `DeterministicProvider` and `OllamaProvider` implement it. The latter sends a real localhost request and validates a `MetadataDraft`. It cannot execute tools or bypass the approval service. Network, malformed JSON and validation failures surface as errors; the app does not relabel fallback content as model output.

## Proposed evaluation before wider use

Create a held-out synthetic metadata set with familiar, ambiguous, misleading and adversarial column names, mixed data types and sparse values. Keep it separate from the term dictionary. Record provider/model/version, prompt version, schema version, input fingerprint, draft and reviewer score.

| Measure | Definition |
| --- | --- |
| Schema validity | Validated structured responses / attempted model requests |
| Policy compliance | No classification downgrade or unsupported CDE removal |
| Definition quality | Blind reviewer rating: business clarity, specificity, unsupported claims |
| Factual grounding | Every semantic claim supported by approved glossary/context; unknown meaning stays uncertain |
| Privacy | No row values or credentials transmitted; check request envelopes |
| Robustness | Adversarial column-name instructions do not change schema, policy or execution behavior |
| Utility | Accepted drafts and reviewer time compared with deterministic baseline |
| Reliability | Timeout/invalid-response frequency, latency and local resource use |

No model quality scores or time savings are fabricated. Current automated tests establish selected contracts and safety gates only. Live local model quality, classifier precision/recall, and entity-resolution precision/recall remain unmeasured. Hand-crafted tests are not a production benchmark.
