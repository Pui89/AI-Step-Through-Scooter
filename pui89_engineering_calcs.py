"""Step-through scooter preliminary chassis, braking, mild-hybrid and wading calculators.

Screening calculations only; not a vehicle dynamics model, component selection,
water-ingress rating, roadworthiness determination or safety approval.
"""
import math

G = 9.80665


def _p(name, value, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} invalid")
    return value


def _driven_wheels(value):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError("driven_wheels must be a positive integer")
    return value


def ideal_braking_distance_m(speed_m_s, deceleration_m_s2):
    speed = _p("speed_m_s", speed_m_s, allow_zero=True)
    deceleration = _p("deceleration_m_s2", deceleration_m_s2)
    return speed * speed / (2.0 * deceleration)


def reaction_distance_m(speed_m_s, reaction_time_s):
    speed = _p("speed_m_s", speed_m_s, allow_zero=True)
    delay = _p("reaction_time_s", reaction_time_s, allow_zero=True)
    return speed * delay


def wheel_torque_nm(wheel_radius_m, tractive_force_n, driven_wheels=1, efficiency=0.85):
    """Equal-share torque per driven wheel; excludes transient loads and gearbox maps."""
    radius = _p("wheel_radius_m", wheel_radius_m)
    force = _p("tractive_force_n", tractive_force_n, allow_zero=True)
    count = _driven_wheels(driven_wheels)
    eta = _p("efficiency", efficiency)
    if eta > 1.0:
        raise ValueError("efficiency must be <= 1")
    return force * radius / (count * eta)


def grade_force_n(total_mass_kg, grade_percent, rolling_resistance=0.015):
    """Signed grade plus rolling resistance; negative values indicate downhill assistance."""
    mass = _p("total_mass_kg", total_mass_kg)
    crr = _p("rolling_resistance", rolling_resistance, allow_zero=True)
    if isinstance(grade_percent, bool) or not isinstance(grade_percent, (int, float)):
        raise ValueError("grade_percent must be finite")
    grade_percent = float(grade_percent)
    if not math.isfinite(grade_percent):
        raise ValueError("grade_percent must be finite")
    angle = math.atan(grade_percent / 100.0)
    return mass * G * (math.sin(angle) + crr * math.cos(angle))


def wheel_speed_rpm(vehicle_speed_m_s, wheel_radius_m):
    speed = _p("vehicle_speed_m_s", vehicle_speed_m_s, allow_zero=True)
    radius = _p("wheel_radius_m", wheel_radius_m)
    return speed / (2.0 * math.pi * radius) * 60.0


def assist_energy_wh(nominal_wh, usable_fraction, conversion_efficiency=0.9):
    energy = _p("nominal_wh", nominal_wh)
    usable = _p("usable_fraction", usable_fraction, allow_zero=True)
    efficiency = _p("conversion_efficiency", conversion_efficiency)
    if usable > 1.0 or efficiency > 1.0:
        raise ValueError("usable fraction and conversion efficiency must be <= 1")
    return energy * usable * efficiency


def hydrostatic_pressure_kpa(depth_m, water_density_kg_m3=998.0):
    """Static gauge pressure at depth; not an IP/water-ingress test result."""
    depth = _p("depth_m", depth_m, allow_zero=True)
    density = _p("water_density_kg_m3", water_density_kg_m3)
    return density * G * depth / 1000.0
