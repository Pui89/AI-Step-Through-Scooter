"""Step-through scooter preliminary chassis, braking and mild-hybrid calculators."""
import math
G=9.80665
def _p(n,x,z=False):
    if not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (x==0 and not z): raise ValueError(f"{n} invalid")
    return float(x)
def ideal_braking_distance_m(speed_m_s,deceleration_m_s2):
    v=_p("speed_m_s",speed_m_s,True); a=_p("deceleration_m_s2",deceleration_m_s2)
    return v*v/(2*a)
def wheel_torque_nm(total_mass_kg,wheel_radius_m,tractive_force_n,efficiency=0.85):
    m=_p("total_mass_kg",total_mass_kg); r=_p("wheel_radius_m",wheel_radius_m); f=_p("tractive_force_n",tractive_force_n,True); eta=_p("efficiency",efficiency)
    if eta>1: raise ValueError("efficiency must be <= 1")
    return f*r/eta
def grade_force_n(total_mass_kg,grade_percent,rolling_resistance=0.015):
    m=_p("total_mass_kg",total_mass_kg); crr=_p("rolling_resistance",rolling_resistance,True)
    if not isinstance(grade_percent,(int,float)) or grade_percent<0: raise ValueError("grade_percent must be non-negative")
    a=math.atan(grade_percent/100); return m*G*(math.sin(a)+crr*math.cos(a))
def assist_energy_wh(nominal_wh,usable_fraction,conversion_efficiency=0.9):
    e=_p("nominal_wh",nominal_wh); f=_p("usable_fraction",usable_fraction); eta=_p("conversion_efficiency",conversion_efficiency)
    if f>1 or eta>1: raise ValueError("fractions must be <= 1")
    return e*f*eta
