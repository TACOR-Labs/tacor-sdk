"""TACOR DATA — dataset schema and contracts shared by every TACOR engine."""

from .schema import (  # noqa: F401
    SCHEMA_VERSION,
    ConflictRecord,
    DatasetMetadata,
    GroundTruthRecord,
    ObservationRecord,
    PredictionRecord,
    to_jsonable,
    validate_schema_version,
)

__all__ = [
    "SCHEMA_VERSION", "ConflictRecord", "DatasetMetadata",
    "GroundTruthRecord", "ObservationRecord", "PredictionRecord",
    "to_jsonable", "validate_schema_version",
]
