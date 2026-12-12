# TACOR Ecosystem Architecture

**TACOR is an engineering ecosystem, not a collection of separate programs.**

Three layers, one dependency direction:

```text
┌─────────────────────────────────────────────────────────────┐
│  APPLICATIONS      TACOR Desktop · Web · CAD Viewer · Tools │
├─────────────────────────────────────────────────────────────┤
│  ENGINES           tacor-sim · tacor-morph · future engines │
├─────────────────────────────────────────────────────────────┤
│  SHARED FOUNDATION tacor-sdk (core · math · data · …)       │
└─────────────────────────────────────────────────────────────┘
        dependencies point DOWNWARD, never upward
```

## Repositories (TACOR-Labs organization)

| Repository                                                   | Layer      | Purpose                                                                                                                                                      |
| ------------------------------------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [`tacor-sdk`](https://github.com/TACOR-Labs/tacor-sdk)       | Foundation | Canonical types (`tacor_core`), math (`tacor_math`), dataset contracts (`tacor_data`); placeholders for geometry, physics, model (TMF), validation, registry |
| [`tacor-sim`](https://github.com/TACOR-Labs/tacor-sim)       | Engine     | Simulation, observation, estimation, prediction, conflict analysis, validation, AI research, viewer                                                          |
| [`morph-evolve`](https://github.com/TACOR-Labs/morph-evolve) | Engine     | Optimization framework (MORPH): objectives, constraints, Pareto, evolution strategies                                                                        |

## Binding architecture rules

1. No TACOR program implements basic mathematics twice — shared math lives in the SDK.
2. Every engine uses the shared SDK data contracts; local mirrors are guarded by contract tests.
3. Engines develop internally independently.
4. Every interface carries a version identifier.
5. All physical quantities have uniquely defined units (SI) — see each repo's formula legend.
6. Models are stored independently of their visualization.
7. Results must be traceable and reproducible (seeds, versions, provenance).
8. **The SDK depends on no engine. The dependency runs engine → SDK, never the reverse.**

## Communication

1. **Library API (now):** engines import SDK packages directly.
2. **Service API (when needed):** standalone processes exchange versioned JSON contracts (e.g. `SimulationRequest` / `SimulationResult`).
3. **Event system (later):** engines publish/subscribe events (e.g. simulation completed → optimization evaluates candidate).

Start as a modular monolith with cleanly separated Python packages; extract services only when there is a concrete need.

## Planned extraction path (from tacor-sim)

Already extracted to the SDK: canonical types, dataset schema/versioning, kinematics math.

Next candidates, extracted only when a second engine actually needs them:

| Candidate                         | From                        | Trigger                                        |
| --------------------------------- | --------------------------- | ---------------------------------------------- |
| Conflict/risk primitives (`VOID`) | tacor-sim conflict_analysis | MORPH constraint evaluation needs risk metrics |
| Calibration & coverage metrics    | tacor-sim data.metrics      | Any engine evaluating uncertainty              |
| Scenario schema                   | tacor-sim core              | Cross-engine scenario exchange                 |
| TMF (model format)                | new                         | CAD viewer or MORPH model descriptions         |

Extraction follows actual second-use, never speculation — duplicated code is
removed only after the shared version passes both engines' test suites.
