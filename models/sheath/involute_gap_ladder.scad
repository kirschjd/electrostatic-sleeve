// Involute sheath - GAP LADDER print (P1). Finds the smallest slice gap your printer holds open.
// Plates are unevenly spaced: slice gaps step up geometrically (g0, g0*ratio, g0*ratio^2, ...), and the
// whole ladder repeats `reps` times round the ring. Every slice is the same plate set, rotated, so each
// gap keeps its width all the way up the print.
// Print upright, bottom wheel on the bed, no supports. Plates as single walls of `lines` extrusions.
// Two-material option (layer-height switch only): part = "insulating" / "conductive" exports the zones
// separately; "all" exports one body; "preview" colours them. Units: mm.

part   = "all";       // "all" | "insulating" | "conductive" | "preview"

/* [Envelope - matches the sweep-tool settings] */
a      = 12;          // base circle
r1     = 21;          // hub radius (bore = 2*r1). Must be > a.
R      = 30.5;        // rim radius
L      = 100;         // length per turn
twist  = 360;         // twist over L (deg)
hand   = 1;           // +1 / -1 flips helix hand

/* [Plates] */
lines  = 3;
lw     = 0.42;        // line width
w      = lines * lw;  // slice wall thickness

/* [Gap ladder] */
reps   = 2;           // ladder repeats round the ring
steps  = 10;          // gaps per ladder
g0     = 0.6;         // nominal smallest gap (rescaled with the others to fill the ring exactly)
ratio  = 1.3;         // each gap = previous * ratio
gaps_manual = [];     // optional: your own gap list for ONE ladder, e.g. [0.5,0.6,0.7,0.8,1,1.2,1.5,2,3,5].
                      // Leave empty to use g0/ratio. A manual list is used as-is (NOT rescaled), so its
                      // total plus plates must equal 2*PI*a/reps; the echo reports any leftover.

/* [Tie rings - sacrificial, outside only; cut off after printing] */
tie_on    = true;     // false = original geometry
tie_pitch = 20;       // spacing along z
tie_t     = 0.8;      // ring thickness (z)
tie_in    = 2;        // radial overlap into the blade tips (inside R)
tie_out   = 1;        // radial extent outside R

/* [Print] */
T_min       = 4;      // minimum wheel thickness
flare_steps = 12;
seg         = 48;     // involute resolution

// ---------- ladder ----------
function sum(l, i = 0) = i >= len(l) ? 0 : l[i] + sum(l, i + 1);
function cum(l, i = 0, acc = 0) = i >= len(l) ? [] : concat([acc], cum(l, i + 1, acc + l[i]));

raw     = [for (k = [0 : steps - 1]) g0 * pow(ratio, k)];
room    = 2 * PI * a / reps - steps * w;              // slice length available for gaps in one ladder
ladder  = len(gaps_manual) > 0 ? gaps_manual : [for (g = raw) g * room / sum(raw)];
leftover = room - sum(ladder);                         // 0 for the auto ladder
gaps    = [for (r = [0 : reps - 1]) for (k = [0 : len(ladder) - 1])
              (k == len(ladder) - 1) ? ladder[k] + leftover : ladder[k]];   // any leftover goes to the widest gap
pitches = [for (g = gaps) (g + w) / a * 180 / PI];    // centreline-to-centreline, as rotation (deg)
phases  = cum(pitches);
N_pl    = len(gaps);

rate     = twist / L;
gmax     = max(gaps);
h_fl     = gmax / 2;                                   // 45 deg flare closes the widest gap
T        = max(T_min, h_fl + 1.5);
dh       = h_fl / flare_steps;
overhang = atan(2 * PI * a / L);

assert(r1 > a, "hub radius r1 must exceed base circle a");
assert(room > 0, "plates too thick for this base circle and count");
assert(min(gaps) > 0, "a gap came out negative: manual list too long");
echo(str("LADDER slice gaps (mm), one ladder: ", [for (g = ladder) round(g * 100) / 100],
         (len(gaps_manual) > 0 ? str("  leftover added to widest gap: ", round(leftover * 100) / 100) : "")));
echo(str("plates ", N_pl, "; wall ", w, " mm; overhang ", round(overhang * 10) / 10, " deg; flare ", round(h_fl * 100) / 100,
         " mm; wheels ", T, " mm; total height ", L + 2 * T, " mm"));
echo(str("tie rings at z = ", tie_on ? [for (k = [1 : ceil(L / tie_pitch) - 1]) T + k * tie_pitch] : "none"));
echo(str("MATERIAL SWITCH HEIGHTS: insulating 0-", T, " | conductive ", T, "-", T + L, " | insulating ", T + L, "-", 2 * T + L));

// ---------- geometry ----------
function inv_pt(v, ph) = let(rho = a * sqrt(1 + v * v), psi = ph + (atan(v) - v * 180 / PI))
                         [rho * cos(psi), rho * sin(psi)];
module ring(ri, ro) { difference() { circle(r = ro, $fn = 160); circle(r = ri, $fn = 160); } }

module band(ph, wd) {
    v1 = sqrt(pow(r1 / a, 2) - 1);
    v2 = sqrt(pow((R + wd) / a, 2) - 1);
    for (i = [0 : seg - 1]) hull() {
        translate(inv_pt(v1 + (v2 - v1) * i / seg, ph))       circle(d = wd, $fn = 12);
        translate(inv_pt(v1 + (v2 - v1) * (i + 1) / seg, ph)) circle(d = wd, $fn = 12);
    }
}

// band k's centreline sits half a wall past the start of its gap budget
module plates2d(wd) {
    intersection() {
        ring(r1, R);
        union() for (k = [0 : N_pl - 1]) band(phases[k], wd);
    }
}

module ties() {
    if (tie_on)
        for (k = [1 : ceil(L / tie_pitch) - 1])
            translate([0, 0, T + k * tie_pitch]) linear_extrude(tie_t) ring(R - tie_in, R + tie_out);
}

function ang(z) = hand * rate * z;

module conductive() {
    translate([0, 0, T]) rotate(ang(-0.01)) translate([0, 0, -0.01])
        linear_extrude(L + 0.02, twist = -hand * rate * (L + 0.02), slices = ceil(L)) plates2d(w);
}

module insulating() {
    linear_extrude(T) ring(r1, R);
    for (i = [0 : flare_steps - 1]) {
        z0 = L + i * dh;
        translate([0, 0, T + z0]) rotate(ang(z0))
            linear_extrude(dh + 0.02, twist = -hand * rate * dh, slices = 2)
                plates2d(min(w + 2 * (i + 1) * dh, w + gmax + 0.2));
    }
    translate([0, 0, T + L + h_fl]) linear_extrude(T - h_fl) ring(r1, R);
}

if (part == "all") { insulating(); conductive(); ties(); }
else if (part == "insulating") insulating();
else if (part == "conductive") conductive();
else if (part == "preview") { color("Gainsboro") insulating(); color("DimGray") conductive(); color("Tomato") ties(); }
