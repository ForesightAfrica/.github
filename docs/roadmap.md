# ForeSight roadmap v2: three tracks (approved; GitHub milestones and issues pending creation)

Sources: FORESIGHT.md (WP v2.0, BP v2, MPE, SIM) and Mawuli's work plan (4 Nov).
Anchor: **Day 1 = Wed 2 Dec 2026.** Calendar days, no holiday gap applied.

## Tracks and owners
| Track | Owner | ID prefix | Scope |
|---|---|---|---|
| Prediction engine | Kwaku | K | Scoring library, meta-analysis, estimators, baselines, shock propagation, backtests; also ontology, curation and the Phase 0 spec decisions |
| Ingestion | Sylvester | S | Uploads, validation, OCR and extraction, anonymisation, vector index contents, review queue backend, official feeds |
| Everything else | Mawuli | M | Architecture, Postgres schema and data layer, audit tables, contracts, API and auth, explanation layer, number validator, brief, dashboard, CI and Terraform, governance docs |

`⇄` marks a dependency on another track's issue. These are the handoff points that can block a person.

## Dates to confirm
- Day 5 falls on Sun 6 Dec, so day-5 items are set to **Mon 7 Dec**. Day 14 = **Tue 15 Dec**.
- Week N ends 2 Dec + 7N days: week 6 = 13 Jan, week 10 = 10 Feb, week 18 = 7 Apr, week 26 = 2 Jun.
- Ghana holidays not absorbed: 25 and 26 Dec, 1 Jan, 7 Jan, 6 Mar, Good Friday 26 Mar, Easter Monday 29 Mar. Any team break moves later dates by the same amount.

## Milestones (7, shared by all tracks)
| # | Milestone | Due | Exit condition |
|---|---|---|---|
| M0 | Phase 0 Foundations: contract freeze | Tue 15 Dec 2026 | Contracts, rubric v0.2, ontology frozen |
| M1 | Phase 1 Thin slice | Wed 10 Feb 2027 | Ingest to edges, baselines, plain-text brief |
| G1 | Gate 1 | Wed 10 Feb 2027 | Extraction accuracy >= 85% on gold set AND >= 60% of priority links with a Tier A or B edge |
| M2 | Phase 2 Scenarios | Wed 7 Apr 2027 | Shock propagation, validator, review queue |
| G2 | Gate 2 | Wed 7 Apr 2027 | Baseline beats naive on >= 60% of backtested series |
| M3 | Phase 3 Validation | Wed 2 Jun 2027 | Expert review, held-out backtests, revision |
| G3 | Gate 3 | Wed 2 Jun 2027 | Three named domain experts find no critical flaw |

## Joint checkpoints (calendar events, not issues)
- Mon 7 Dec: contract drafts out (M-02) and schema design (M-01)
- Fri 11 Dec: Phase 0 decisions checkpoint. If more than 3 of the 8 decisions K-02..K-08 and M-04..M-07 are still open, move the freeze rather than freeze with gaps
- Tue 15 Dec: contract freeze review (all three sign: K-17, S-06, M-13)
- Wed 13 Jan: week-6 tripwire. No working backtest harness (K-21) means the equilibrium solver (K-32) comes out of the first build
- Wed 10 Feb, Wed 7 Apr, Wed 2 Jun: gate reviews

## Labels
`track:prediction`, `track:ingestion`, `track:platform`; `phase-0`..`phase-3`; `gate-1`..`gate-3`; `spec-decision`, `build`, `test`, `docs`, `risk-tripwire`; `hard-rule` (WP 12.1 enforcement); `cross-track` for issues with a dependency across tracks.

---
# TRACK K: Prediction engine (Kwaku)

## Phase 0, 2 to 15 Dec
- **K-01 Freeze ontology (~25 indicators) and ~30 priority links** | Fri 4 Dec | none | Files committed with a version tag. S-xx canonicalisation depends on it
- **K-02 Define pooled-SE to statistical-confidence function** | Fri 11 Dec | none | `spec-decision`. Formula written, hand-computed example, versioned in scoring library. Blocks edge creation (spec gap 2)
- **K-03 Decide interim Tier B weight for Phase 1** | Fri 11 Dec | none | `spec-decision`. Fixtures use 0.6 as placeholder; calibration deferred to K-33 (gap 3)
- **K-04 Clarify P "temporal fit" vs Y recency** | Fri 11 Dec | none | `spec-decision`. No double-counting (gap 4)
- **K-05 Define score immutability per rubric version** | Fri 11 Dec | none | `spec-decision`. Re-grade creates a new record (gap 6)
- **K-06 Resolve "regression discontinuity" causal tag** | Fri 11 Dec | none | `spec-decision`. Add estimator spec or remove tag (gap 8)
- **K-07 Reconcile the two dataset-score weightings and outlier rules** | Fri 11 Dec | ⇄ S-02 | `spec-decision`. One weighting; WP 5.4 is default (gap 7)
- **K-08 Decide SHAP-style vs edge-based driver contributions** | Fri 11 Dec | none | `spec-decision`. PredictionResult driver format fixed, agreed with Mawuli
- **K-09 Propose individual-track factor and tier ceiling test plan** | Tue 15 Dec | none | `spec-decision`. Test plan for calibration; no value fixed without data
- **K-10 Review contract drafts (PredictionResult, EvidenceRecord)** | Fri 11 Dec | ⇄ M-02 | Comments resolved
- **K-11 Shared scoring library skeleton** | Fri 11 Dec | K-04, K-05 | `hard-rule`. Pure functions; rubric version stored on every output
- **K-12 42-paper SIM table as regression test** | Tue 15 Dec | K-11 | `hard-rule`. Fixture rows H1, H12, H3, H5, H2, E1, E3, E10 pass
- **K-13 Hand-code 15 papers for the extraction gold set** | Tue 15 Dec | none | 15 papers coded (other 15 are S-03). Per-link A/B coverage instrumented from first run
- **K-14 Write up rubric v0.2** | Tue 15 Dec | K-02..K-06 | All 9 v0.2 changes captured
- **K-15 Nominate three Gate 3 domain experts** | Tue 15 Dec | none | Names recorded and agreed with the other two owners
- **K-16 Amend White Paper for BP v2** | Tue 15 Dec | ⇄ M-04, M-05 | Private-first ordering and individual track in WP 5.2, 8.2, 10, 12.2
- **K-17 Contract freeze sign-off** | Tue 15 Dec | K-10 | `hard-rule`

## Phase 1: Thin slice, 16 Dec to 10 Feb
- **K-20 Effect-size standardisation** | Wed 20 Jan | K-11 | Known-answer fixtures
- **K-21 Backtest harness (week-6 tripwire)** | Wed 13 Jan | ⇄ M-23 | `risk-tripwire`. Rolling origin, naive and ETS benchmarks
- **K-22 Meta-analysis: fixed and random effects, I-squared, DISCREPANT flag** | Wed 27 Jan | ⇄ S-13, K-20 | Hand-computed fixtures
- **K-23 Edge confidence and causal tag on edges** | Wed 27 Jan | K-02, K-22 | Rubric version stored on every edge
- **K-24 Baseline forecasts per sub-silo (Prophet/Darts/SARIMA)** | Wed 3 Feb | K-21, ⇄ S-05 | 80% and 95% intervals, MAE and RMSE
- **K-25 Population-weighted regional forecasts** | Wed 3 Feb | ⇄ M-22 | Uses census table
- **K-26 Gate 1: per-link Tier A/B coverage report** | Wed 10 Feb | K-23, ⇄ S-13 | `gate-1`. Number against the 60% threshold, per priority link
- **K-27 Week-6 tripwire report** | Wed 13 Jan | K-21 | `risk-tripwire`. Go or cut K-32

## Phase 2: Scenarios, 11 Feb to 7 Apr
- **K-30 Causal estimators (OLS, IV/2SLS, DiD, Granger, threshold)** | Wed 3 Mar | K-23 | Known-answer tests with diagnostics
- **K-31 Monte Carlo shock propagation to PredictionResult** | Wed 17 Mar | K-23, K-08 | Drivers carry edge ID, tier, weight, causal tag, sources; risk probability from simulation
- **K-32 Equilibrium solver for feedback loops (conditional on K-27)** | Wed 31 Mar | K-31 | Dropped if tripwire failed
- **K-33 Calibrate Tier B weight on the backtest** | Wed 7 Apr | K-21 | Value set and versioned in rubric
- **K-34 Gate 2: baseline vs naive on backtested series** | Wed 7 Apr | K-24 | `gate-2`. Result against 60%

## Phase 3: Validation, 8 Apr to 2 Jun
- **K-40 Run scenarios for the expert-review briefs** | Wed 21 Apr | K-31 | PredictionResults handed to M-40
- **K-41 Held-out backtests** | Wed 5 May | K-34 | Results documented
- **K-42 Engine revisions from expert review** | Wed 26 May | ⇄ M-43 | Critical flaws closed

---
# TRACK S: Ingestion (Sylvester)

## Phase 0, 2 to 15 Dec
- **S-01 Review contract drafts (EvidenceRecord, SeriesRecord, retrieve)** | Fri 11 Dec | ⇄ M-02 | Comments resolved
- **S-02 Provide validation-check thresholds and outlier rules for score reconciliation** | Wed 9 Dec | none | Input to K-07
- **S-03 Hand-code 15 papers for the extraction gold set** | Tue 15 Dec | none | 15 papers coded (other 15 are K-13)
- **S-04 Ingest born-digital PDFs end to end** | Tue 15 Dec | ⇄ M-02 | One PDF to an evidence record, on a local fixture store
- **S-05 Connect 5 official series** | Tue 15 Dec | ⇄ M-02 | 5 series validated into SeriesRecord
- **S-06 Contract freeze sign-off** | Tue 15 Dec | S-01 | `hard-rule`

## Phase 1: Thin slice
- **S-10 Validation service: 8 checks with unit tests** | Wed 13 Jan | K-07 | Known-bad datasets rejected
- **S-11 Document-type classifier** | Wed 13 Jan | none | `hard-rule`. Protocols and registries ineligible; qualitative routed to separate track
- **S-12 Anonymisation module (salted HMAC, k=10, small-cell suppression)** | Wed 20 Jan | ⇄ M-02 | `hard-rule`. SeriesRecord k-anonymity >= 10 enforced
- **S-13 Extraction pipeline to evidence records; confidence < 0.6 to review queue** | Wed 27 Jan | S-03, K-13, S-11 | `hard-rule`. Low-confidence items never reach the graph
- **S-14 Variable canonicalisation to the ontology** | Wed 27 Jan | K-01 | Embedding similarity plus manual mapping table
- **S-15 Vector index build and `retrieve(query, filters)`** | Wed 3 Feb | ⇄ M-07, ⇄ M-22 | Tier filter tested; Tier C returned only as labelled context
- **S-16 Official-feed connectors (maximum 15)** | Wed 3 Feb | S-05 | First cut if the slice slips more than 3 weeks (risk 4)
- **S-17 Gate 1: field-level extraction accuracy on gold set** | Wed 10 Feb | S-13 | `gate-1`. Number against 85%

## Phase 2: Scenarios
- **S-20 Review queue backend and API** | Wed 3 Mar | S-13 | Accept, modify, reject logged with who, when, why
- **S-21 OCR for scanned PDFs (Textract) and table extraction at scale** | Wed 24 Mar | S-13 | Born-digital stays first priority
- **S-22 Corpus screening to build the Tier A seed** | Wed 31 Mar | K-01 | Measured Tier A rate replaces the 20% planning assumption
- **S-23 Qualitative-track routing with CERQual-style confidence fields** | Wed 31 Mar | S-11 | Directional edges only, never in the math

## Phase 3: Validation
- **S-30 Blocked-source handling (citation-only context)** | Wed 5 May | none | Licensing-blocked sources kept as context only
- **S-31 Extraction fixes from expert review** | Wed 26 May | ⇄ M-43 | Critical flaws closed

---
# TRACK M: Platform and outputs (Mawuli)

## Phase 0, 2 to 15 Dec
- **M-01 Architecture document and Postgres schema design** | Mon 7 Dec | none | Silos, append-only sub-silos, graph tables, census table, audit tables, quarantine schema with role model
- **M-02 Contract drafts with fixtures; commit the 21-check validator** | Mon 7 Dec | M-01 | JSON Schema 2020-12 for the 4 contracts, in the repo
- **M-03 Contract change-note template and process** | Fri 11 Dec | none | `hard-rule`. Signed by all three owners
- **M-04 Decide terminology: "credential" vs evidence grade** | Fri 11 Dec | none | `spec-decision`. `credential_issued` and dashboard wording resolved before freeze
- **M-05 Add individual-track optional fields to contracts** | Fri 11 Dec | none | `spec-decision`. Optional fields only; value set by K-09
- **M-06 Validator number-matching rules** | Fri 11 Dec | none | `spec-decision`. Percent, fractions, rounding, word-numbers, structural numerals, derived numbers; placeholder-substitution option assessed
- **M-07 Decide vector index** | Fri 11 Dec | none | `spec-decision`. OpenSearch k-NN, Milvus or pgvector (pgvector needs WP sign-off)
- **M-08 CI and Terraform ownership: repo CI with contract validation** | Fri 11 Dec | M-02 | Validator runs in CI
- **M-09 Reconcile the 7 closed v1-era issues** | Fri 11 Dec | none | K8s skeleton vs Step Functions/Fargate; mark superseded or reopen
- **M-10 README, FORESIGHT.md, CLAUDE.md, docs/ skeleton** | Fri 11 Dec | none | README matches WP v2.0
- **M-11 Scenario brief template** | Tue 15 Dec | ⇄ K-08 | Warning band rule (more than half drivers association-only) coded
- **M-12 Number validator on fixtures** | Tue 15 Dec | M-06 | `hard-rule`. Rejects a deliberately altered figure
- **M-13 Run freeze review; publish frozen schemas v1.0** | Tue 15 Dec | K-17, S-06 | `hard-rule`

## Phase 1: Thin slice
- **M-20 Hash-chained audit tables with verify job** | Fri 18 Dec | M-01 | Chain per silo; head anchored outside the DB
- **M-21 Tier C and quarantine role isolation with CI test** | Fri 18 Dec | M-01 | `hard-rule`. Test connects as prediction role and cannot read quarantine
- **M-22 Data layer live (Aurora, S3, versioned sub-silos, census table)** | Wed 6 Jan | M-01 | Sylvester and Kwaku can read and write
- **M-23 Prediction and realised-value storage** | Fri 8 Jan | M-22 | Needed by K-21 for the week-6 tripwire
- **M-24 Generate TypeScript types from JSON Schemas** | Fri 18 Dec | M-13 | API cannot drift from contracts
- **M-25 Decide hosted vs self-hosted LLM** | Fri 15 Jan | none | `spec-decision`. Check provider data terms
- **M-26 Legal check on storing extracted facts vs full text** | Wed 3 Feb | none | Decision recorded
- **M-27 Public API and OpenAPI spec** | Wed 3 Feb | M-22 | Two public endpoints served, errors and rate limits documented
- **M-28 Plain-text brief on real data (no fixtures)** | Mon 8 Feb | M-11, ⇄ K-24 | Baseline plus evidence coverage; scenario content waits for K-31
- **M-29 Gate 1 pack and design-partner prospect list** | Wed 10 Feb | M-28 | `gate-1`. Named private-sector prospects (BP stage 1)

## Phase 2: Scenarios
- **M-30 Enterprise API with Cognito JWT** | Wed 3 Mar | M-27 | Scenario, provenance and synthesize endpoints
- **M-31 Explanation service with live number validator** | Wed 24 Mar | M-12, M-25, ⇄ K-31 | `hard-rule`. Retries capped; template fallback
- **M-32 Review queue UI** | Wed 31 Mar | ⇄ S-20 | Accept, modify, reject
- **M-33 Dashboard: scenario workspace** | Wed 7 Apr | M-30, ⇄ K-31 | Baseline vs scenario with intervals, tiers, coverage

## Phase 3: Validation
- **M-40 Expert-review packet** | Wed 21 Apr | K-15, ⇄ K-40 | Briefs sent to the three reviewers
- **M-41 Brief export** | Wed 12 May | M-31 | Export format
- **M-42 Governance documents and contributor agreement** | Wed 5 May | none | Compliance dashboard scope defined
- **M-43 Revisions from review** | Wed 26 May | M-40 | Critical flaws closed
- **M-44 Demo script and recorded walkthrough** | Wed 2 Jun | M-31 | Walkthrough recorded
- **M-45 Gate 3: expert-panel verdict** | Wed 2 Jun | M-43, M-44, ⇄ K-42, ⇄ S-31 | `gate-3`. Three named domain experts (K-15) have reviewed the briefs and none finds a critical flaw; verdict recorded against the criterion

## Deliberately deferred (no gate or acceptance test depends on them)
Chat (`/enterprise/query/synthesize` UI), region explorer map, evidence catalogue, institution admin and leaderboard, Environment silo, individual-track implementation. Decide whether to schedule after Gate 3.

## Cross-track handoffs that can block someone
1. M-02 (7 Dec) blocks K-10, S-01, S-04, S-05
2. M-22/M-23 (6 and 8 Jan) block K-21 (13 Jan)
3. S-13 (27 Jan) blocks K-22, K-26
4. K-01 (4 Dec) blocks S-14, S-22
5. K-31 (17 Mar) blocks M-31 and M-33
6. S-20 (3 Mar) blocks M-32
