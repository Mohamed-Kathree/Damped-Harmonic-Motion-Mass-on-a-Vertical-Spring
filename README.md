# 🌀 Damped Harmonic Motion — Mass on a Vertical Spring

> A GlowScript/VPython simulation of a mass undergoing damped oscillation on a vertical spring, compared in real time against an undamped reference — both solved numerically via Euler integration.

![VPython](https://img.shields.io/badge/VPython-GlowScript%202.7-5C2D91?style=flat-square&logo=python&logoColor=white)
![Physics](https://img.shields.io/badge/Topic-Damped%20Harmonic%20Motion-1B3A5C?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

---

## Overview

A mass of 1 kg hangs from a spring (k = 10 N/m) attached to a fixed ceiling. Unlike simple harmonic motion, this system includes a **velocity-dependent drag force** that removes energy from the system on every oscillation, causing the amplitude to decay over time. The simulation runs two systems in parallel:

- **Damped oscillator** (blue) — spring + gravity + drag
- **Undamped reference** (red) — spring + gravity, no drag

Plotting both together makes the energy dissipation effect directly visible: the damped curve's amplitude shrinks with each cycle while the undamped reference maintains constant amplitude.

---

## Physics & Equations

### 1. Forces acting on the damped mass

Three forces act on the damped oscillator simultaneously:

#### Spring restoring force (Hooke's Law)
```
F_spring = −k × y
```
Always directed toward the natural rest position of the spring (not the equilibrium with gravity). Acts upward when the mass is below this point, downward when above.

#### Gravitational force
```
F_gravity = m × g       (g = 9.81 m/s², acting downward)
```
Constant throughout the simulation.

#### Velocity-dependent drag (linear damping)
```
F_drag = b × v
```
where `b = 0.5 kg/s` is the damping coefficient. This force always opposes motion — it removes energy from the system on every oscillation cycle, causing amplitude decay. Linear (viscous) damping is proportional to velocity, as opposed to quadratic drag which is proportional to v².

---

### 2. Net force and acceleration — damped oscillator

```
F_net = F_spring − F_drag − F_gravity
      = (−k × y) − (b × v) − (m × g)

a = F_net / m
  = (−k × y − b × v − m × g) / m
```

Note the sign convention: both drag and gravity are subtracted because both act in opposition to the spring's restoring tendency when the mass is below equilibrium.

---

### 3. Net force and acceleration — undamped reference

The reference system is identical but with the drag term removed:

```
F_net_ref = F_spring − F_gravity
          = (−k × y) − (m × g)

a_ref = F_net_ref / m
```

This is **not** the standard textbook SHM equation (which uses equilibrium as reference and cancels gravity). Here gravity is retained explicitly, so the undamped reference oscillates around a shifted centre — the natural hanging position where `k × y_eq = m × g`.

---

### 4. Damping regime

The behaviour of a damped oscillator depends on the **damping ratio** `ζ`:

```
ζ = b / (2 × √(k × m))
  = 0.5 / (2 × √(10 × 1))
  = 0.5 / 6.325
  ≈ 0.079
```

Since `ζ < 1`, this system is **underdamped** — it oscillates with exponentially decaying amplitude rather than creeping slowly back to rest. The theoretical envelope of the decaying amplitude follows:

```
A(t) = A₀ × e^(−(b / 2m) × t)
```

where `A₀ = 2.46 m` is the initial amplitude and `b / 2m = 0.25 s⁻¹` is the decay constant.

---

### 5. Damped angular frequency

Damping slightly reduces the oscillation frequency compared to undamped SHM:

```
ω₀ = √(k / m) = √(10 / 1) = √10 ≈ 3.162 rad/s    (natural frequency)

ω_d = ω₀ × √(1 − ζ²)
    = 3.162 × √(1 − 0.079²)
    ≈ 3.162 × 0.997
    ≈ 3.153 rad/s                                    (damped frequency)
```

The difference is small for light damping (`ζ ≈ 0.079`), so the two curves oscillate at nearly the same rate — but the damped amplitude visibly shrinks.

---

### 6. Numerical integration (Euler method)

Both systems are advanced in discrete time steps of `h = 0.01 s`. At each step:

```
a(t)     = F_net(t) / m

v(t + h) = v(t) + a(t) × h
y(t + h) = y(t) + v(t + h) × h
```

This is applied independently to both the damped and undamped systems. The spring force and drag are recomputed from the updated position and velocity at every step, so the feedback between motion and force is captured correctly.

---

### 7. Spring visual update

The rendered helix tracks the mass at each step:

```
Spring.axis.y = y_mass − 6
```

where 6 is the y-offset of the spring's ceiling attachment point.

---

### 8. Stopping condition

```
Time ≤ Stop_Time    (Stop_Time = 10 s)
```

---

## Methodology

```
1. Initialise both masses at y = −2.46 m (max extension), v = 0
2. Compute initial forces for both systems
3. Loop until t = 10 s:
   a. Damped system:
      i.  Compute drag:      F_drag   = b × v
      ii. Compute spring:    F_spring = −k × y
      iii.Compute net force: F_net    = F_spring − F_drag − F_gravity
      iv. Compute accel:     a        = F_net / m
      v.  Update velocity:   v       += a × h
      vi. Update position:   y       += v × h
   b. Undamped reference:
      i.  Compute spring:    F_spring = −k × y_ref
      ii. Compute net force: F_net    = F_spring − F_gravity
      iii.Compute accel:     a        = F_net / m
      iv. Update velocity:   v       += a × h
      v.  Update position:   y       += v × h
   c. Move 3D mass and spring to damped position
   d. Plot both curves
   e. Advance time: t += h
4. Print final damped position and velocity
```

---

## Outputs

| Graph | Description |
|---|---|
| **Position v Time (damped)** | Blue — damped oscillator position y(t), amplitude decaying over time |
| **Position v Time (SHM)** | Red — undamped reference position y(t), constant amplitude |

Overlaying the two makes the energy loss from damping immediately visible.

---

## Parameters

| Parameter | Symbol | Value | Unit |
|---|---|---|---|
| Spring constant | `k` | 10 | N/m |
| Mass | `m` | 1 | kg |
| Damping coefficient | `b` | 0.5 | kg/s |
| Initial amplitude | `A` | 2.46 | m |
| Gravitational acceleration | `g` | 9.81 | m/s² |
| Natural angular frequency | `ω₀` | √(k/m) ≈ 3.162 | rad/s |
| Damping ratio | `ζ` | b / (2√km) ≈ 0.079 | — |
| Decay constant | `b/2m` | 0.25 | s⁻¹ |
| Time step | `h` | 0.01 | s |
| Simulation duration | `T` | 10 | s |

---

## Running the simulation

1. Go to [glowscript.org](https://www.glowscript.org) and sign in
2. Create a new program and paste the source code
3. Click **Run** — the 3D spring-mass system and two position graphs render in-browser
4. Observe the damped (blue) curve's amplitude shrinking each cycle against the steady undamped (red) reference
5. The console prints final position and velocity of the damped mass on completion

> No local installation required — GlowScript runs entirely in the browser.

---

## Comparison with the undamped SHM simulation

| Property | Undamped SHM | Damped SHM |
|---|---|---|
| Drag term | None | `b × v` |
| Amplitude over time | Constant | Decays as `A₀ · e^(−bt/2m)` |
| Reference curve | Analytical cosine solution | Numerical undamped Euler |
| k value | 270 N/m | 10 N/m |
| m value | 70 kg | 1 kg |
| Gravity in equations | Implicit (equilibrium reference) | Explicit in F_net |

---

## Physics context

This simulation models **underdamped oscillation** — the most common real-world scenario, seen in car suspension systems, pendulum clocks with air resistance, and RLC electrical circuits. The drag term `b × v` represents viscous damping, analogous to a dashpot (shock absorber) in a mechanical system or a resistor dissipating energy in an electrical circuit. The exponential decay of amplitude is a direct consequence of energy being continuously removed at a rate proportional to the square of the velocity.

---

*Part of a series of physics and mathematical modelling simulations built in VPython.*
