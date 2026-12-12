"""TACOR MATH — shared math for all TACOR engines."""

from .kinematics import (  # noqa: F401
    Vec3,
    integrate_constant_acceleration,
    vec3_add,
    vec3_distance,
    vec3_norm,
    vec3_scale,
)

__all__ = ["Vec3", "integrate_constant_acceleration", "vec3_add", "vec3_distance", "vec3_norm", "vec3_scale"]
