# Step-Through Scooter — Engineering calculator module v1.1

## Included screening calculations

- Ideal constant-deceleration braking distance: d = v² / (2a)
- Reaction-delay distance: d = v × reaction time
- Signed grade and rolling-resistance force: F = m g (sin(theta) + Crr cos(theta))
- Equal-share per-driven-wheel torque: T = F r / (N eta)
- No-slip wheel speed: rpm = v / (2 pi r) × 60
- Usable mild-hybrid assist energy: Eusable = Enominal × usable fraction × conversion efficiency
- Static hydrostatic gauge pressure: p = rho g h

## Scooter-specific use

The project direction remains petrol-primary mild hybrid; this calculator does not convert the scooter to a battery EV. At the 200 mm wading-depth target, static hydrostatic pressure in 998 kg/m³ water is approximately 1.96 kPa gauge. This is only a static pressure reference. It does not establish splash, wave, spray, moving-water, thermal-cycle, capillary or electrical-ingress protection.

## Input validation

All numeric inputs reject booleans, strings, NaN and infinities. Grade is signed to represent downhill assistance. Driven-wheel count must be a positive integer. Usable-energy fraction is bounded to [0, 1] and conversion efficiency to (0, 1].

## Limitations

The calculators omit acceleration transients, tyre slip, braking latency, brake fade, suspension motion, frame flex, rider movement, wheel load transfer, motor/engine torque curves, belt/chain/gearbox maps, battery voltage sag, thermal derating, water pressure transients and component aging. Wheel torque is a steady equal-share estimate, not a motor or gearbox specification. Braking distance excludes sensing and reaction time.

No frame strength, fatigue life, braking compliance, wet grip, water ingress, road legality or vehicle certification is established. Physical tests and market-specific motorcycle approval remain mandatory.
