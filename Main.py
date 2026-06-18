GlowScript 2.7 VPython

# =============================================================================
# Damped Harmonic Motion — Mass on a Vertical Spring with Drag
# Compares a damped oscillator (with velocity-dependent drag) against
# an undamped reference (pure SHM, no drag) — both driven numerically
# =============================================================================


# ── Scene Objects ─────────────────────────────────────────────────────────────

Student = cylinder(
    pos    = vector(0, -2.46, 0),
    axis   = vector(0, 1, 0),
    radius = 2,
    length = 1,
    color  = vector(255/255, 255/255, 255/255),
    vel    = vector(0, 0, 0),
    acc    = vector(0, 0, 0),
    mass   = 0,
    charge = 0
)

# Reference lines — max displacement, equilibrium, min displacement
Max = box(
    pos     = vector(0, 2.46, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Equilibrium = box(
    pos     = vector(0, 0, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Min = box(
    pos     = vector(0, -2.46, 0),
    size    = vector(10, 0.1, 0.1),
    color   = vector(255/255, 255/255, 255/255),
    opacity = 0.34,
    vel     = vector(0, 0, 0),
    acc     = vector(0, 0, 0),
    mass    = 0,
    charge  = 0
)

Ceiling = box(
    pos    = vector(0, 7, 0),
    size   = vector(10, 2, 0),
    color  = vector(51/255, 51/255, 255/255),
    vel    = vector(0, 0, 0),
    acc    = vector(0, 0, 0),
    mass   = 0,
    charge = 0
)

Spring = helix(
    pos       = vector(0, 6, 0),
    axis      = vector(0, Student.pos.y + Ceiling.pos.y, 0),
    radius    = 0.1,
    length    = 6,
    coils     = 20,
    thickness = 0.1,
    size      = vector(1, 2, 1),
    color     = vector(255/255, 255/255, 0/255),
    vel       = vector(0, 0, 0),
    acc       = vector(0, 0, 0),
    mass      = 0,
    charge    = 0
)


# ── Graphs ────────────────────────────────────────────────────────────────────
# Two separate graphs: one for the damped oscillator, one for the undamped reference

X_T_Graph  = graph(title='Position v Time (damped)')
X_T        = gdots(color=vector(0/255,   0/255, 153/255))   # Damped (numerical)

X_T_damped = graph(title='Position v Time (SHM)')
y_t_Theory = gdots(color=vector(255/255, 0/255,   0/255))   # Undamped reference (numerical)


# ── Physical Constants & Parameters ───────────────────────────────────────────

b         = 0.5     # Damping coefficient         (kg/s)
A         = 2.46    # Initial amplitude           (m)
Stop_Time = 10      # Simulation duration         (s)
g         = 9.81    # Gravitational acceleration  (m/s²)
k         = 10      # Spring constant             (N/m)
m         = 1       # Mass                        (kg)
h         = 0.01    # Time step                   (s)


# ── Initial Conditions ────────────────────────────────────────────────────────

Time = 0

# Damped oscillator — starts at max extension, at rest
MVn  = 0       # Initial velocity    (m/s)
MYn  = -2.46   # Initial position    (m)
Yn0  = -2.46   # Initial position reference (m)

# Undamped reference — same starting conditions, no drag
TVn  = 0
TYn  = -2.46

# Forces — damped oscillator
Fg   = m * g                    # Weight (N)
Fs   = (-1 * k) * MYn          # Spring force (N)
drag = b * MVn                  # Velocity-dependent drag (N)
Fnet = (Fs - drag) - Fg         # Net force on damped mass (N)
MAcc = Fnet / m                 # Acceleration of damped mass (m/s²)

# Forces — undamped reference
Tfs   = (-1 * k) * TYn         # Spring force on reference mass (N)
TFnet = Tfs - Fg                # Net force on reference mass (N)
Tacc  = TFnet / m               # Acceleration of reference mass (m/s²)


# ── Simulation Loop ───────────────────────────────────────────────────────────

while Time <= Stop_Time:

    rate(100, wait)

    # ── Damped oscillator ──────────────────────────────────────────────────
    drag = b * MVn                  # Drag proportional to current velocity
    Fs   = (-1 * k) * MYn          # Spring restoring force
    Fnet = (Fs - drag) - Fg        # Net force: spring − drag − weight
    MAcc = Fnet / m

    # Euler integration
    MVn = MVn + MAcc * h
    MYn = MYn + MVn  * h

    # ── Undamped reference (no drag) ───────────────────────────────────────
    Tfs   = (-1 * k) * TYn         # Spring restoring force only
    TFnet = Tfs - Fg               # Net force: spring − weight (no drag)
    Tacc  = TFnet / m

    # Euler integration
    TVn = TVn + Tacc * h
    TYn = TYn + TVn  * h

    # ── Update 3D scene (damped mass drives the visual) ────────────────────
    Student.pos.y = MYn
    Spring.axis.y = MYn - 6

    # ── Plot ───────────────────────────────────────────────────────────────
    y_t_Theory.plot(Time, TYn)   # Undamped reference
    X_T.plot(Time, MYn)          # Damped oscillator

    Time = Time + h


# ── Result ────────────────────────────────────────────────────────────────────

print('Final position (damped):', MYn)
print('Final velocity (damped):', MVn)
