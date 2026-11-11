// Involute sheath - GAP LADDER v5 (E8: first two-material sheath print).
// Changes from v4:
//   - Ladder trimmed to the usable range: smallest gap 1.0 mm (0.6 bridged; 0.77 dropped as a latex/stringing short risk),
//     widest ~3 mm (old 3.7-6.25 mm gaps dropped). The ring circumference 2*PI*a must still be filled, so the trimmed
//     ladder repeats 4 times instead of 2: 24 plates (12 GND, 12 HV) instead of 20.
//   - Optional manual ladder (gaps_manual) is now rescaled to fill the ring, so you can list any gaps you like.
//   - Upright test COUPONS on the same bed: insulating foot (same height as the bottom wheel, so it switches material
//     at the same layer) and a conductive blade above it. Faces are layer-lined, like the sheath plates.
//     They are the clamping-force controls for E7, coated in the same latex session as the sheath.
//
// Unchanged from v4: GND ring (bottom, even plates), HV ring (top, odd plates), breakaway mesh cage, top flare.
// Materials by height (echoed): 0-T_bot insulating | free length conductive | top flare + wheel insulating.
// part = "insulating" / "conductive" for two-body export, "all" single body, "preview" coloured.
// Units: mm. Print upright, bottom wheel on the bed, no supports.

part   = "preview";   // "all" | "insulating" | "conductive" | "preview"

/* [Envelope] */
a      = 12;
r1     = 21;          // hub radius (bore = 2*r1). Must be > a.
R      = 30.5;        // plate rim radius
L      = 100;         // free length (= length per turn)
twist  = 360;
hand   = 1;

/* [Plates] */
lines  = 2;
lw     = 0.42;
w      = lines * lw;

/* [Gap ladder] */
reps   = 4;           // ladder repeats round the ring (4 x 6 = 24 plates, even, so rings work)
steps  = 6;
g0     = 1.0;         // nominal smallest gap; rescaled with the rest to fill the ring exactly
ratio  = 1.25;
gaps_manual = [];     // e.g. [0.8, 1.0, 1.3, 1.7, 2.2, 3.0] - RESCALED to fill the ring (shape kept, values shift)

/* [Rings] */
rings       = true;
ring_off    = 3.0;
ring_w      = 2.5;
ring_h      = 4.0;
notch_d     = 0.8;
top_gap     = 2.0;
conn_in     = 0.6;
lug_dz      = 0.2;

/* [Cage] */
cage        = true;
cage_wall   = 0.84;
neck_h      = 1.0;
post_w      = 1.5;
post_pitch  = 4.0;
tab_dz      = 10;     // E6: unsupported TPU walls degrade by ~6 cm; keep tab rows <= 10 mm apart
tab_w       = 1.2;
tab_h       = 0.6;
cage_mesh   = true;
band_h      = 2.0;
web         = 1.6;
base_h      = 2.0;
top_h       = 1.0;
win_min     = 3.0;
stagger     = false;

/* [Coupons] */
coupons     = false;
cp_n        = 4;      // number of coupons (two clamping pairs)
cp_w        = 20;     // blade width
cp_h        = 40;     // conductive blade height above the foot (stays under the ~6 cm wobble limit)
cp_foot_w   = 8;      // foot depth (stability on the bed)
cp_x        = 52;     // distance from the sheath axis to the coupon row
cp_pitch    = 26;     // centre spacing between coupons in a row (must exceed cp_w)

/* [Print] */
T_min       = 4;
flare_steps = 12;
seg         = 48;

// ---------- ladder ----------
function sum(l, i = 0) = i >= len(l) ? 0 : l[i] + sum(l, i + 1);
function cum(l, i = 0, acc = 0) = i >= len(l) ? [] : concat([acc], cum(l, i + 1, acc + l[i]));
shape    = len(gaps_manual) > 0 ? gaps_manual : [for (k = [0 : steps - 1]) g0 * pow(ratio, k)];
n_step   = len(shape);
room     = 2 * PI * a / reps - n_step * w;
ladder   = [for (g = shape) g * room / sum(shape)];
gaps     = [for (r = [0 : reps - 1]) for (g = ladder) g];
phases   = cum([for (g = gaps) (g + w) / a * 180 / PI]);
N_pl     = len(gaps);

rate   = twist / L;
gmax   = max(gaps);
h_fl   = gmax / 2;
T_top  = max(T_min, h_fl + 1.5);
T_bot  = T_top;
dh     = h_fl / flare_steps;
v1     = sqrt(pow(r1 / a, 2) - 1);
v2     = sqrt(pow(R / a, 2) - 1);
rim_off = atan(v2) - v2 * 180 / PI;

rc_in  = R + ring_off;
rc_out = rc_in + ring_w;
rc_mid = (rc_in + rc_out) / 2;
z_g0   = T_bot;                 z_g1 = z_g0 + ring_h;
z_h1   = T_bot + L - top_gap;   z_h0 = z_h1 - ring_h;
ramp   = rc_in + 0.5 - R;
cage_lo = z_g1 + neck_h;        cage_hi = z_h0 - neck_h;
tab_rows = [for (z = [cage_lo + base_h + band_h : tab_dz : cage_hi - top_h - band_h]) z];
wheel_ro = rings ? rc_out : R;

assert(r1 > a, "hub radius r1 must exceed base circle a");
assert(room > 0, "plates too thick for this base circle and count");
assert(!rings || N_pl % 2 == 0, "rings need an even plate count");
assert(!rings || z_h0 - ramp > z_g1 + 5, "free length too short for both rings");
assert(!coupons || cp_x - cp_foot_w / 2 > wheel_ro + 5, "coupons too close to the sheath");
assert(!coupons || cp_pitch > cp_w + 3, "coupons in a row would touch: raise cp_pitch");
echo(str("LADDER gaps (mm), one ladder of ", n_step, ", x", reps, ": ", [for (g = ladder) round(g * 100) / 100]));
echo(str("plates ", N_pl, " (", N_pl / 2, " GND / ", N_pl / 2, " HV); overhang ", round(atan(2 * PI * a / L) * 10) / 10,
         " deg; wheels ", T_bot, " mm; total height ", T_bot + L + T_top, " mm; bottom wheel dia ", 2 * wheel_ro));
echo(str("rings: ", rings ? str("GND z ", z_g0, "-", z_g1, ", HV z ", round(z_h0 * 100) / 100, "-", round(z_h1 * 100) / 100) : "off",
         " | cage z ", cage_lo, "-", round(cage_hi * 100) / 100, ", ", len(tab_rows), " tab rows"));
echo(str("coupons: ", coupons ? str(cp_n, " x ", cp_w, " x ", w, " mm blades, conductive z ", T_bot, "-", T_bot + cp_h) : "off"));
echo(str("MATERIAL BY HEIGHT: 0-", T_bot, " insulating | ", T_bot, "-", T_bot + L, " conductive only | ",
         T_bot + L, "-", T_bot + L + T_top, " insulating"));

// ---------- geometry helpers ----------
function inv_pt(v, ph) = let(rho = a * sqrt(1 + v * v), psi = ph + (atan(v) - v * 180 / PI))
                         [rho * cos(psi), rho * sin(psi)];
module ring(ri, ro) { difference() { circle(r = ro, $fn = 160); circle(r = ri, $fn = 160); } }
module band(ph, wd) {
    vb = sqrt(pow((R + wd) / a, 2) - 1);
    for (i = [0 : seg - 1]) hull() {
        translate(inv_pt(v1 + (vb - v1) * i / seg, ph))       circle(d = wd, $fn = 12);
        translate(inv_pt(v1 + (vb - v1) * (i + 1) / seg, ph)) circle(d = wd, $fn = 12);
    }
}
module band_seg(ph, wd, ra, rb, n = 6) {
    va = sqrt(pow(ra / a, 2) - 1); vb = sqrt(pow(rb / a, 2) - 1);
    for (i = [0 : n - 1]) hull() {
        translate(inv_pt(va + (vb - va) * i / n, ph))       circle(d = wd, $fn = 12);
        translate(inv_pt(va + (vb - va) * (i + 1) / n, ph)) circle(d = wd, $fn = 12);
    }
}
module plates2d(wd) {
    intersection() { ring(r1, R); union() for (k = [0 : N_pl - 1]) band(phases[k], wd); }
}
module ext2d(par, ro) {
    intersection() {
        ring(R - conn_in, ro);
        union() for (k = [0 : N_pl - 1]) if (k % 2 == par) band_seg(phases[k], w, R - conn_in - 0.5, rc_in + 1.5);
    }
}
function ang(z) = hand * rate * (z - T_bot);
module twisted(z0, h) {
    translate([0, 0, z0]) rotate(ang(z0)) linear_extrude(h, twist = -hand * rate * h, slices = max(2, ceil(h))) children();
}

// ---------- rings ----------
module ring_solid(z0) {
    translate([0, 0, z0]) rotate_extrude($fn = 160) polygon([
        [rc_in, 0], [rc_out, 0], [rc_out, ring_h / 2 - notch_d], [rc_out - notch_d, ring_h / 2],
        [rc_out, ring_h / 2 + notch_d], [rc_out, ring_h], [rc_in, ring_h]]);
}
module gnd_ring() {
    ring_solid(z_g0);
    twisted(z_g0 - 0.01, ring_h + 0.01) ext2d(0, rc_in + 0.5);
}
module hv_ring() {
    ring_solid(z_h0);
    twisted(z_h0, ring_h) ext2d(1, rc_in + 0.5);
    for (zz = [z_h0 - ramp : lug_dz : z_h0 - lug_dz / 2]) {
        e = zz + lug_dz - (z_h0 - ramp);
        twisted(zz, lug_dz + 0.01) ext2d(1, R + e);
    }
}

// ---------- cage ----------
module necks() {
    n = floor(2 * PI * rc_mid / post_pitch);
    for (z = [z_g1 - 0.01, z_h0 - neck_h]) for (i = [0 : n - 1]) rotate(i * 360 / n)
        translate([rc_mid - cage_wall / 2, -post_w / 2, z]) cube([cage_wall, post_w, neck_h + 0.02]);
}
module cage_shell() {
    ri = rc_mid - cage_wall / 2;
    difference() {
        translate([0, 0, cage_lo - 0.01]) linear_extrude(cage_hi - cage_lo + 0.02) ring(ri, ri + cage_wall);
        if (cage_mesh) for (j = [0 : len(tab_rows)]) {
            z0 = j == 0 ? cage_lo + base_h : tab_rows[j - 1] + band_h / 2;
            z1 = j == len(tab_rows) ? cage_hi - top_h : tab_rows[j] - band_h / 2;
            hgt = z1 - z0;
            if (hgt >= win_min) {
                n = floor(2 * PI * ri / (hgt + web));
                for (i = [0 : n - 1]) rotate((i + (stagger ? (j % 2) * 0.5 : 0)) * 360 / n)
                    translate([ri - 1, 0, (z0 + z1) / 2]) rotate([0, 90, 0])
                        linear_extrude(cage_wall + 2) rotate(45) square(hgt / sqrt(2), center = true);
            }
        }
    }
}
module cage_all() {
    necks();
    cage_shell();
    for (z = tab_rows) for (k = [0 : N_pl - 1])
        rotate(phases[k] + rim_off + ang(z)) translate([R - 0.5, -tab_w / 2, z - tab_h / 2])
            cube([rc_mid - R + 0.5, tab_w, tab_h]);
}

// ---------- coupons (two rows of cp_n/2, either side of the sheath) ----------
function cp_pos(i) = let(side = i % 2 == 0 ? 1 : -1, j = floor(i / 2), m = ceil(cp_n / 2))
                     [side * cp_x, (j - (m - 1) / 2) * cp_pitch];
module coupon_foot(i) {
    translate(cp_pos(i)) translate([-cp_foot_w / 2, -cp_w / 2, 0]) cube([cp_foot_w, cp_w, T_bot]);
}
module coupon_blade(i) {
    translate(cp_pos(i)) translate([-w / 2, -cp_w / 2, T_bot - 0.01]) cube([w, cp_w, cp_h + 0.01]);
}

// ---------- bodies ----------
module shaft() { twisted(T_bot - 0.01, L + 0.02) plates2d(w); }
module top_wheel_ins() {
    for (i = [0 : flare_steps - 1]) {
        z0 = T_bot + L + i * dh;
        twisted(z0, dh + 0.02) plates2d(min(w + 2 * (i + 1) * dh, w + gmax + 0.2));
    }
    translate([0, 0, T_bot + L + h_fl]) linear_extrude(T_top - h_fl) ring(r1, R);
}
module conductive() {
    shaft();
    if (rings) { gnd_ring(); hv_ring(); }
    if (cage) cage_all();
    if (coupons) for (i = [0 : cp_n - 1]) coupon_blade(i);
}
module insulating() {
    linear_extrude(T_bot) ring(r1, wheel_ro);
    top_wheel_ins();
    if (coupons) for (i = [0 : cp_n - 1]) coupon_foot(i);
}

if (part == "all") { insulating(); conductive(); }
else if (part == "insulating") insulating();
else if (part == "conductive") conductive();
else if (part == "preview") { color("Gainsboro") insulating(); color("DimGray") conductive(); }
