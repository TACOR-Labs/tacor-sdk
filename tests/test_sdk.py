"""Shared SDK tests: canonical types, math, and dataset schema."""


def test_vec3_distance_matches_math_dist():
    import math
    from tacor_math import vec3_distance
    assert vec3_distance((0.0, 0.0), (3.0, 4.0, 0.0)) == 5.0
    assert vec3_distance((1.0, 1.0, 1.0), (1.0, 1.0, 1.0)) == 0.0
    assert vec3_distance((0.0, 0.0), (1.0, 0.0)) == 1.0


import pytest  # noqa: E402


def test_kinematics_integration_exact():
    from tacor_math import integrate_constant_acceleration
    pos, vel = integrate_constant_acceleration((0.0, 0.0), (1.0, 0.0, 0.0), (2.0, 0.0, 0.0), 0.5)
    assert pos == pytest.approx((0.75, 0.0, 0.0))
    assert vel == pytest.approx((2.0, 0.0, 0.0))


def test_canonical_types_importable_and_frozen():
    import dataclasses
    from tacor_core import SimulationObject, TrueState
    obj = SimulationObject(object_id="a")
    assert dataclasses.is_dataclass(obj) and obj.__dataclass_params__.frozen
    state = TrueState(object_id="a", timestamp=0.0, position=(0.0, 0.0), velocity=(0.0, 0.0))
    assert state.object_id == "a"


def test_static_object_with_velocity_rejected():
    from tacor_core import ScenarioDefinition, SimulationObject
    with pytest.raises(ValueError):
        ScenarioDefinition(name="bad", objects=(SimulationObject(object_id="s", is_static=True, velocity=(1.0, 0.0)),))


def test_dataset_schema_version_available():
    from tacor_data import SCHEMA_VERSION, validate_schema_version
    assert SCHEMA_VERSION
    validate_schema_version({"schema_version": SCHEMA_VERSION})
    with pytest.raises(ValueError):
        validate_schema_version({"schema_version": "0.0.1"})



