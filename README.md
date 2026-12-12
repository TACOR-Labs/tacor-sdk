# TACOR SDK

**Shared foundation for all TACOR engines and applications.**

![Status](https://img.shields.io/badge/status-foundation-blue)
![Language](https://img.shields.io/badge/language-Python-blue)

TACOR SDK is the dependency-free base layer of the TACOR ecosystem. Every
engine (SIM, MORPH-EVOLVE, future engines) and every application builds on
these shared types, contracts, and libraries — instead of re-implementing
vectors, geometry, physics units, datasets, or validation.

**Binding rule:** TACOR SDK depends on no engine. The dependency always
points from an engine toward the SDK, never the other way.

## Components

| Component          | Purpose                                                            | Status                                           |
| ------------------ | ------------------------------------------------------------------ | ------------------------------------------------ |
| `tacor_core`       | Canonical data types, statuses, versioning rules                   | Implemented (extracted from tacor-sim Phase 1–3) |
| `tacor_math`       | Shared 3D vector, kinematics, distance helpers                     | Implemented (minimal, grows on demand)           |
| `tacor_geometry`   | Geometric primitives and overlap checks                            | Placeholder interface                            |
| `tacor_physics`    | Units, constants, reusable physical models                         | Placeholder interface                            |
| `tacor_model`      | TACOR Model Format (TMF) — engine-independent model representation | Placeholder interface                            |
| `tacor_data`       | Dataset schema, provenance, dataset contracts                      | Implemented (schema versioning rules)            |
| `tacor_validation` | Constraint and plausibility checks                                 | Placeholder interface                            |
| `tacor_registry`   | Component and version registration                                 | Placeholder interface                            |

## Design rules

1. No engine-specific imports anywhere in this repository.
2. Every interface carries a schema/version identifier.
3. All physical quantities carry explicit units (SI).
4. Types are frozen, serializable, and deterministic.

## Usage

```python
from tacor_core import ScenarioDefinition, SimulationObject, DataStatus
from tacor_math import vec3_distance
```

Engines pin a minimum SDK version and may not fork shared functionality.
