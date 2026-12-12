"""Shared 3D math helpers for all TACOR engines.

Deliberately dependency-free (no numpy requirement at this layer) so any
engine or application can use it. Grows on demand — never forks per engine.
"""

from __future__ import annotations

import math
from typing import Sequence

Vec3 = tuple[float, float, float]


def _pad3(a: Sequence[float]) -> tuple[float, float, float]:
    """Accept 2D or 3D input, always return a 3-tuple (z defaults to 0)."""
    values = [float(c) for c in a]
    while len(values) < 3:
        values.append(0.0)
    return (values[0], values[1], values[2])


def vec3_distance(a: Sequence[float], b: Sequence[float]) -> float:
    """Euclidean distance ‖a − b‖ (2D inputs are padded to 3D with z=0)."""
    pa, pb = _pad3(a), _pad3(b)
    return math.sqrt(
        (pa[0] - pb[0]) ** 2 + (pa[1] - pb[1]) ** 2 + (pa[2] - pb[2]) ** 2
    )


def vec3_norm(a: Sequence[float]) -> float:
    """‖a‖ — Euclidean length (2D inputs are padded to 3D with z=0)."""
    p = _pad3(a)
    return math.sqrt(p[0] ** 2 + p[1] ** 2 + p[2] ** 2)


def vec3_add(a: Sequence[float], b: Sequence[float]) -> Vec3:
    return (float(a[0]) + float(b[0]), float(a[1]) + float(b[1]), float(a[2]) + float(b[2]))


def vec3_scale(a: Sequence[float], s: float) -> Vec3:
    return (float(a[0]) * s, float(a[1]) * s, float(a[2]) * s)


def integrate_constant_acceleration(
    position: Vec3, velocity: Vec3, acceleration: Vec3, dt: float
) -> tuple[Vec3, Vec3]:
    """Exact kinematics under constant acceleration over dt (see FORMULA_LEGEND §2.1)."""
    if dt <= 0.0:
        raise ValueError("dt must be positive")
    p, v, a = _pad3(position), _pad3(velocity), _pad3(acceleration)
    new_position = (
        p[0] + v[0] * dt + 0.5 * a[0] * dt * dt,
        p[1] + v[1] * dt + 0.5 * a[1] * dt * dt,
        p[2] + v[2] * dt + 0.5 * a[2] * dt * dt,
    )
    new_velocity = (v[0] + a[0] * dt, v[1] + a[1] * dt, v[2] + a[2] * dt)
    return new_position, new_velocity
