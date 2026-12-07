# Learn the accelerator incrementally

The goal is to understand, run, change and defend the application independently. Work in short sessions. Do not memorize the interview answers without tracing their evidence. AI-assisted code is material to study and validate, not proof of personal expertise.

## Session 1 — Run the client story (20 minutes)

Install using README instructions and open the dashboard. Visit all eleven pages without changing data. Explain Atlas Harbor Financial's business problem in two sentences. Identify one business outcome, one technical defect, one organizational constraint and one uncertainty.

**Knowledge check:** Is the metadata target observed performance? No: it is an illustrative input. Are maturity scores calculated from CSVs? No: they are self-assessed judgments.

**Exercise:** Change the business priority and pilot budget in Client Discovery. Save, restart the application and verify persistence. Find `save_config` in `store.py` and trace Pydantic validation → transaction → revision → audit.

## Session 2 — Understand the source and catalog (25 minutes)

Read `data/customers.csv`, then `seed_catalog` and `profile` in `catalog.py`. There are twelve source rows from two systems and nine columns. Blank metadata is intentional. Follow the pandas operations that count null-like empty strings and distinct values.

Completeness denominator = nine columns × seven required attributes = 63 cells. The initial seed completes 35 cells, so metadata completeness is 55.56%. Ownership coverage requires both owner and steward; three of nine columns qualify, or 33.33%.

**Exercise:** On paper, count completed metadata fields for email. Generate an email draft, but do not approve it yet. Verify that the current completeness does not change.

**Knowledge check:** Why distinguish a physical qualified name from a glossary term? Identity and business meaning change differently and are not interchangeable.

## Session 3 — Trace a metadata approval (25 minutes)

Open `models.py` and find `MetadataDraft`. Explain the fields and why unknown keys are rejected. Then trace `Store.propose`, `Store.decide`, `_validate_metadata` and `_audit`.

**Exercise:** Generate a draft as Consultant; edit the owner/steward to fictional roles; submit; switch to Data Steward; enter a rationale; approve. Observe the catalog and audit. Try approving as Consultant and explain the rejection.

**Knowledge check:** Is selecting Data Steward proof of enterprise identity? No. The demo enforces logical role rules but lacks authentication. Why are stale drafts rejected? The evidence may have changed since drafting; refresh and review again.

## Session 4 — Execute and challenge quality rules (30 minutes)

Read `quality.py`. Trace one customer through completeness, source-key uniqueness, email format, valid DOB and nonnegative finite income. Each row has five checks: 12 × 5 = 60 baseline checks. Five failures produce 55/60 × 100 = 91.67%.

**Exercise:** Locate the failed R002 email and propose the source-backed normalized value `avery.stone@example.test`. Approve as Data Steward. Predict the new score before opening Value Realization: 56/60 = 93.33% before any other changes.

**Exercise:** Try a negative income and a non-`.test` email. Explain which validation rejects each. Find why raw source rows do not change even after approval.

**Knowledge check:** Does a passed email-format rule prove the email belongs to the person? No. Does a nonnegative income prove accuracy? No.

## Session 5 — Understand matching evidence (30 minutes)

Read `mdm.py`. For R001/R002, normalize email/phone, compare DOB and calculate name similarity. Email agreement adds 0.60, DOB agreement 0.25 and identical name 0.15, producing 1.00. This is an explainable score, not a probability. Source-key uniqueness is a different question: two systems can have unique local keys while referring to the same real-world customer.

R005/R006 share contact evidence but have different valid DOB values. Inspect the conflict flag. The hard gate blocks merging even if other signals look strong.

**Exercise:** In a temporary copy of the data used by a test, change a DOB and predict candidate behavior. Do not change the default dataset while presenting an existing engagement; source refresh/versioning is not implemented.

**Knowledge check:** Why can transitive merging be dangerous? A↔B and B↔C similarities do not prove A and C are one entity. What is missing before production? Labeled evaluation, blocking, scalable processing and reversible mastering.

## Session 6 — Create a golden record (25 minutes)

Trace `golden_record`. CORE is the synthetic authority for name, DOB and income; CRM for contact fields. Values must be valid and nonempty. Freshness and a stable ID break ties. Each field records the selected source row and rule.

**Exercise:** Correct R002 first, then propose R001/R002 and approve as Domain Owner. Confirm twelve preserved source rows, eleven effective rows and one approved group. Inspect income provenance: R001/CORE supplies 82000. Contact email comes from R002/CRM after trimming.

**Knowledge check:** Does one merge mean 100% duplicate-record reduction? No: one redundant row out of twelve is 8.33%; one of three baseline eligible pairs is 33.33% resolution. Those denominators answer different questions.

**Exercise:** Try correcting a member after mastering. The app blocks it because re-mastering is not implemented. Explain why silently keeping a stale golden value would be worse.

## Session 7 — Separate deterministic and generative AI (25 minutes)

Read `llm.py`. `Provider` defines one contract. The deterministic implementation uses a curated dictionary. The Ollama implementation sends a real localhost request and validates the returned JSON with Pydantic.

**Exercise:** Run the default mode with no model or keys. Inspect `test_provider_boundary_and_no_raw_values` and identify exactly what it proves. If you install a local model separately, compare a draft with the deterministic output and write down unsupported claims or unclear wording. Do not relabel deterministic output as model-generated.

**Knowledge check:** Why can a model not downgrade a classification? Observed policy evidence is authoritative over drafting assistance. Why is mocked success not live-model quality? It tests a contract, not model behavior across unseen inputs.

## Session 8 — Explain consultant prioritization and viability (30 minutes)

Read `consulting.py`. Trace one roadmap row, its capability gap, priority formula, person-week assumption and dependencies. Compare technical feasibility with organizational readiness and capacity.

Business-case defaults: 20 analysts × 5 searches/week × 48 weeks × 15 minutes saved / 60 × 0.6 adoption × 0.5 realization = 360 annual capacity hours. At $75/hour that is $27,000 gross value; minus $12,000 operating cost gives $15,000 annual net capacity value. After $90,000 implementation, year-one net is −$75,000; simple payback is six years if assumptions hold.

**Exercise:** Predict the effect of adoption 0.3, then change the assumption and verify. Change target discovery time above the current time; savings are floored at zero. Distinguish capacity value from actual budget savings.

**Knowledge check:** Can you responsibly say this project saved a company $27,000? No. The organization and assumptions are fictional; benefits are modeled.

## Session 9 — Understand generated consulting artifacts (20 minutes)

Read `deliverables.py`. Choose the executive report, MDM strategy and KPI framework. Trace each number back to state or a function. Generate the ZIP from the app and compare it before/after an approved change.

**Exercise:** Add a sentence explaining one business assumption to the appropriate generated deliverable, then verify the ZIP includes it. Avoid copying a manually edited sample report back into the generator without understanding the source.

**Knowledge check:** Why are dynamically generated documents useful? They keep reports and application evidence consistent. What still needs consulting judgment? Client discovery, interpretation, sign-off, procurement and change management.

## Session 10 — Make and defend a code change (40 minutes)

Create a feature branch. Add a new registered quality rule for ten-digit normalized phone length, with an explicit completeness/validity decision. Write a passing and failing test **before** changing `evaluate`. Update the denominator documentation: six rules mean 72 baseline checks. Do not keep claiming the old 60-check baseline.

Suggested sequence:

```bash
git checkout -b learning/phone-quality-rule
pytest -q
# edit accelerator/quality.py and add tests
pytest -q
streamlit run app.py --server.address 127.0.0.1
```

**Knowledge check:** Which metrics and documents change when you add a rule? Quality score, failed checks, rule framework and baseline explanation; metadata completeness does not automatically change.

## Independent-readiness checklist

- Explain one data defect, one ownership decision and one budget tradeoff without reading a script.
- Trace a proposal from UI to validated database write and audit event.
- Calculate the key KPI denominators and explain target versus observation.
- Show why the conflicting DOB pair is blocked and where field provenance comes from.
- Distinguish live local code, synthetic actors, compatible exports and proposed enterprise integrations.
- Explain one test failure or limitation and a credible next improvement.
- Make a small code change, test it, demonstrate it and describe AI assistance honestly.

You do not need to claim mastery of every vendor platform to demonstrate sound consulting judgment and a hands-on learning process.
