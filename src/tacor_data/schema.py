"""Canonical dataset schema for TACOR SIM.

Schema versioning rule (Phase 3, 6.1): every exported record carries
``schema_version``. Old datasets must remain identifiable and interpretable
even after SIM data models change.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Optional

SCHEMA_VERSION = "1.0.0"


@dataclass(frozen=True)
class GroundTruthRecord:
    """A true simulated state. Ground truth is stored separately from
    observations and must never enter observation-only model inputs."""

    schema_version: str
    scenario_id: str
    seed: int
    object_id: str
    timestamp: float
    position: Optional[tuple[float, float, float]]
    velocity: Optional[tuple[float, float, float]]
    acceleration: Optional[tuple[float, float, float]]
    is_static: bool = False
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ObservationRecord:
    """An actually available observation, including explicit missing-data
    representation. Missing values (``None``) are distinguishable from valid
    numerical zero values."""

    schema_version: str
    scenario_id: str
    seed: int
    object_id: str
    timestamp: float
    position: Optional[tuple[float, float, float]]  # None = missing
    velocity: Optional[tuple[float, float, float]]  # None = missing
    position_mask: tuple[bool, bool, bool]
    velocity_mask: tuple[bool, bool, bool]
    position_std_m: float
    velocity_std_m_s: float
    quality: float
    source: str
    measurement_delay_s: float
    status: str
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PredictionRecord:
    """One reference prediction point with unambiguous horizon metadata."""

    schema_version: str
    scenario_id: str
    seed: int
    object_id: str
    model_id: str
    reference_timestamp: float   # explicit reference time (6.4)
    horizon_s: float             # explicit horizon (6.4)
    target_timestamp: float
    position: Optional[tuple[float, float, float]]
    uncertainty_radius_m: float
    status: str
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ConflictRecord:
    schema_version: str
    scenario_id: str
    seed: int
    object_a: str
    object_b: str
    timestamp: float
    status: str
    minimum_distance_m: Optional[float]
    uncertainty_m: float
    overlap_probability: Optional[float]
    reason: str


@dataclass(frozen=True)
class DatasetMetadata:
    """Experiment metadata for full reproducibility (6.2)."""

    schema_version: str
    dataset_id: str
    created_at: str
    tacor_sim_version: str
    generator_code_version: str
    scenario_ids: tuple[str, ...]
    seeds: tuple[int, ...]
    split: str
    generation_parameters: dict[str, Any] = field(default_factory=dict)


def validate_schema_version(record: dict[str, Any]) -> None:
    version = record.get("schema_version")
    if version != SCHEMA_VERSION:
        raise ValueError(
            f"Unsupported schema version {version!r}; expected {SCHEMA_VERSION!r}"
        )


def to_jsonable(record: Any) -> dict[str, Any]:
    data = asdict(record)
    for key, value in list(data.items()):
        if isinstance(value, tuple):
            data[key] = list(value)
    return data
