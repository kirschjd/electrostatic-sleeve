// Involute sheath - GAP LADDER v3: (1) breakaway support cage, (2) optional in-wheel bus rings (needs mid-layer
// material changes; NOT possible with TPU on a P2S), (3) WIRING LUGS: no material changes inside a layer.
//
// (3) LUGS (lugs = true): each plate continues past the rim for a short height, forming a small lug with a V-groove
//     wire seat. Even (GND) plates have lugs in a lower tier, odd (HV) plates in an upper tier. Wrap one bare copper
//     wire round each tier, pull it tight into the grooves and twist the ends: one wire joins all GND plates, the other
//     all HV plates. The lugs are part of the plates, so every layer stays single-material.
//
// (1) CAGE: a thin sacrificial cylinder just outside the plate rims, joined to every plate by small tabs at
//     regular heights. It stops tall plates shaking under the nozzle. After printing, cut the tabs and peel
//     the cage off. It must not stay on: it ties all plates together.
// (2) BUS RINGS (bus = true): two conductive rings buried in the BOTTOM wheel.
//       - HV ring (inner, exposed as a band in the bore) joins the ODD plates.
//       - GND ring (outer, exposed as a band on the outside of the wheel) joins the EVEN plates.
//     Each plate enters the wheel only over half its width (odd: hub half, even: rim half), so each plate
//     touches only its own ring. Mid-layer material switching is confined to the bottom wheel.
//
// Material is decided per body, and every layer of the free length is conductive only:
//   part = "insulating" -> wheels, top flare, bus separators, cage below the free length
//   part = "conductive" -> plates, plate stubs, bus rings, cage alongside the free length
//   Export both, load them as ONE multi-part object in the slicer, assign filaments.
//   part = "preview" colours them; part = "all" is one body (single-material test prints, e.g. PLA).
// Units: mm. Print upright, bottom wheel on the bed, no supports.

part   = "all";   // "all" | "insulating" | "conductive" | "preview"

/* [Envelope] */
a      = 12;          // base circle
r1     = 21;          // hub radius (bore = 2*r1). Must be > a.
R      = 30.5;        // rim radius
L      = 40;         // free length (= length per turn)
twist  = 144;         // twist over L (deg)
hand   = 1;

/* [Plates] */
lines  = 3;
lw     = 0.42;
w      = lines * lw;

/* [Gap ladder] */
reps   = 2;
steps  = 10;
g0     = 0.6;
ratio  = 1.3;
gaps_manual = [];     // optional single-ladder gap list (used as-is; leftover goes to the widest gap)

/* [Cage] */
cage        = true;
cage_gap    = 3.0;    // radial clearance between plate rims / wheels and the cage wall
cage_wall   = 0.84;   // cage wall thickness (2 lines)
tab_dz      = 10;     // height between tab rows. PLA ~20-25 is plenty; TPU ~10 (or less)
tab_w       = 1.2;    // tab width along the rim
tab_h       = 0.6;    // tab height (3 layers at 0.2)
tab_start   = 5;      // height of the first tab row above the bottom wheel
cage_mesh   = true;   // true: open diamond mesh so you can reach the tabs; false: solid wall
band_h      = 2.0;    // solid hoop band at each tab row (the tabs land on its middle)
web         = 1.6;    // narrowest web between neighbouring diamond windows
base_h      = 2.0;    // solid foot of the cage above the bottom-wheel top (cage is solid below that)
top_h       = 1.0;    // solid rim at the top of the cage
win_min     = 3.0;    // spans shorter than this stay solid
stagger     = false;  // false: windows line up vertically, leaving 2 mm 'necks' in each band that are easy to snip

/* [Wiring lugs] */
lugs        = true;
lug_ext     = 4.0;    // how far a lug sticks out past the rim; also the wire's clearance to the other polarity
lug_h       = 6.0;    // lug height
lug_z_gnd   = 2.0;    // bottom of the GND (even) tier, above the bottom wheel
tier_gap    = 4.0;    // vertical clearance between the two tiers
notch_d     = 0.8;    // wire-seat groove depth (45 deg V)
lug_dz      = 0.2;    // slice step for the lug geometry (= layer height)

/* [Bus rings] */
bus         = false;  // true for electrical builds
skin        = 1.0;    // insulating skin under the rings (bed side)
bus_h       = 1.6;    // ring height (8 layers at 0.2)
stub_h      = 3.0;    // insulating layer between rings and plate bases; also the HV stand-off
bus_sep     = 3.0;    // radial insulating gap between the two rings / stub halves

/* [Print] */
T_min       = 4;
flare_steps = 12;
seg         = 48;

// ---------- ladder ----------
function sum(l, i = 0) = i >= len(l) ? 0 : l[i] + sum(l, i + 1);
function cum(l, i = 0, acc = 0) = i >= len(l) ? [] : concat([acc], cum(l, i + 1, acc + l[i]));
raw      = [for (k = [0 : steps - 1]) g0 * pow(ratio, k)];
room     = 2 * PI * a / reps - steps * w;
ladder   = len(gaps_manual) > 0 ? gaps_manual : [for (g = raw) g * room / sum(raw)];
leftover = room - sum(ladder);
gaps     = [for (r = [0 : reps - 1]) for (k = [0 : len(ladder) - 1])
               (k == len(ladder) - 1) ? ladder[k] + leftover : ladder[k]];
phases   = cum([for (g = gaps) (g + w) / a * 180 / PI]);
N_pl     = len(gaps);

rate   = twist / L;
gmax   = max(gaps);
h_fl   = gmax / 2;
T_top  = max(T_min, h_fl + 1.5);
T_bot  = bus ? skin + bus_h + stub_h : T_top;
rm     = (r1 + R) / 2;
dh     = h_fl / flare_steps;
v1     = sqrt(pow(r1 / a, 2) - 1);
v2     = sqrt(pow(R / a, 2) - 1);
rim_off = atan(v2) - v2 * 180 / PI;                    // polar angle of a plate's rim point vs its phase

assert(r1 > a, "hub radius r1 must exceed base circle a");
assert(room > 0, "plates too thick for this base circle and count");
assert(min(gaps) > 0, "a gap came out negative");
assert(!bus || N_pl % 2 == 0, "bus rings need an even plate count");
assert(!bus || (rm - bus_sep / 2) - r1 > 2 && R - (rm + bus_sep / 2) > 2, "plates too narrow for two bus rings");
echo(str("LADDER gaps (mm): ", [for (g = ladder) round(g * 100) / 100]));
echo(str("plates ", N_pl, "; overhang ", round(atan(2 * PI * a / L) * 10) / 10, " deg; bottom wheel ", T_bot,
         " mm; top wheel ", T_top, " mm; total height ", T_bot + L + T_top, " mm"));
echo(str("cage: ", cage ? str("ID ", 2 * (R + cage_gap), " mm, tab rows every ", tab_dz, " mm") : "off",
         " | bus rings: ", bus ? str("HV inner r ", r1, "-", rm - bus_sep / 2, ", GND outer r ", rm + bus_sep / 2, "-", R,
         ", at z ", skin, "-", skin + bus_h) : "off"));
echo(str("lugs: ", lugs ? str("GND (even) tier z ", T_bot + lug_z_gnd, "-", T_bot + lug_z_gnd + lug_h, ", HV (odd) tier z ", T_bot + lug_z_hv, "-", T_bot + lug_z_hv + lug_h, " above bed; wire seats at r = ", R + lug_ext - notch_d) : "off"));
echo(str("MATERIAL BY HEIGHT: ", bus ? str("0-", T_bot, " mixed (bus wheel)") : str("0-", T_bot, " insulating"),
         " | ", T_bot, "-", T_bot + L, " conductive only | ", T_bot + L, "-", T_bot + L + T_top, " insulating"));

// ---------- geometry ----------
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
function lug_e(t) = t < 0 || t > lug_h ? -1 :
    let(tg = lug_ext + (lug_h - lug_ext) / 2)
    min(t, lug_ext) - max(0, notch_d - abs(t - tg));
module band_seg(ph, wd, ra, rb, n = 6) {
    va = sqrt(pow(ra / a, 2) - 1); vb = sqrt(pow(rb / a, 2) - 1);
    for (i = [0 : n - 1]) hull() {
        translate(inv_pt(va + (vb - va) * i / n, ph))       circle(d = wd, $fn = 12);
        translate(inv_pt(va + (vb - va) * (i + 1) / n, ph)) circle(d = wd, $fn = 12);
    }
}
module lug_tier(par, z0) {          // par: 0 = even (GND), 1 = odd (HV); z0 above the bottom wheel
    for (zz = [z0 : lug_dz : z0 + lug_h - lug_dz / 2]) {
        e = lug_e(zz - z0 + lug_dz / 2);
        if (e > 0.05)
            translate([0, 0, T_bot + zz]) rotate(ang(zz))
                linear_extrude(lug_dz + 0.01, twist = -hand * rate * lug_dz)
                    intersection() {
                        ring(R - 0.6, R + e);
                        union() for (k = [0 : N_pl - 1]) if (k % 2 == par) band_seg(phases[k], w, R - 1, R + lug_ext + 1.5);
                    }
    }
}
lug_z_hv = lug_z_gnd + lug_h + tier_gap;
module plates2d(wd, sel = "all") {   // sel: "all" | "odd" | "even"
    intersection() {
        ring(r1, R);
        union() for (k = [0 : N_pl - 1])
            if (sel == "all" || (sel == "odd" && k % 2 == 1) || (sel == "even" && k % 2 == 0)) band(phases[k], wd);
    }
}
function ang(z) = hand * rate * z;

// --- conductive bodies ---
module shaft() {
    translate([0, 0, T_bot]) rotate(ang(-0.01)) translate([0, 0, -0.01])
        linear_extrude(L + 0.02, twist = -hand * rate * (L + 0.02), slices = ceil(L)) plates2d(w);
}
module bus_conductive() {
    hv_ro = rm - bus_sep / 2;  gnd_ri = rm + bus_sep / 2;
    translate([0, 0, skin]) linear_extrude(bus_h) { ring(r1 - 0.01, hv_ro); ring(gnd_ri, R + 0.01); }   // rings
    translate([0, 0, skin + bus_h - 0.01]) linear_extrude(stub_h + 0.03) {                               // stubs
        intersection() { plates2d(w, "odd");  circle(r = hv_ro, $fn = 160); }
        difference()   { plates2d(w, "even"); circle(r = gnd_ri, $fn = 160); }
    }
}
// --- insulating bodies ---
module bottom_wheel_ins() {
    if (bus) difference() {
        linear_extrude(T_bot) ring(r1, R);
        bus_conductive();
    }
    else linear_extrude(T_bot) ring(r1, R);
}
module top_wheel_ins() {
    for (i = [0 : flare_steps - 1]) {
        z0 = L + i * dh;
        translate([0, 0, T_bot + z0]) rotate(ang(z0))
            linear_extrude(dh + 0.02, twist = -hand * rate * dh, slices = 2)
                plates2d(min(w + 2 * (i + 1) * dh, w + gmax + 0.2));
    }
    translate([0, 0, T_bot + L + h_fl]) linear_extrude(T_top - h_fl) ring(r1, R);
}
// --- cage (split by height so each layer stays single-material in the free length) ---
tab_rows = [for (z = [tab_start : tab_dz : L - 2]) z];
module cage_shell(rc) {
    // Solid shell, or a mesh: solid hoop bands at every tab row, diamond windows between them.
    // All window edges are at 45 deg, so the mesh prints without support.
    difference() {
        linear_extrude(T_bot + L) ring(rc, rc + cage_wall);
        if (cage_mesh) {
            for (j = [0 : len(tab_rows) ]) {
                z0 = j == 0 ? T_bot + base_h : T_bot + tab_rows[j - 1] + band_h / 2;
                z1 = j == len(tab_rows) ? T_bot + L - top_h : T_bot + tab_rows[j] - band_h / 2;
                hgt = z1 - z0;
                if (hgt >= win_min) {
                    n = floor(2 * PI * rc / (hgt + web));               // square diamonds: width = height
                    for (i = [0 : n - 1])
                        rotate((i + (stagger ? (j % 2) * 0.5 : 0)) * 360 / n)
                            translate([rc - 1, 0, (z0 + z1) / 2]) rotate([0, 90, 0])
                                linear_extrude(cage_wall + 2) rotate(45) square(hgt / sqrt(2), center = true);
                }
            }
        }
    }
}
module cage_all() {
    rc = R + (lugs ? lug_ext : 0) + cage_gap;
    cage_shell(rc);
    for (z = tab_rows) for (k = [0 : N_pl - 1]) {
        th = phases[k] + rim_off + ang(z);
        translate([0, 0, T_bot + z]) rotate(th)
            translate([R - 0.5, -tab_w / 2, -tab_h / 2]) cube([rc - R + 1.0, tab_w, tab_h]);
    }
}
module cage_part(lo, hi) {
    intersection() { cage_all(); translate([-500, -500, lo]) cube([1000, 1000, hi - lo]); }
}

module conductive() {
    shaft();
    if (bus) bus_conductive();
    if (lugs) { lug_tier(0, lug_z_gnd); lug_tier(1, lug_z_hv); }
    if (cage) cage_part(T_bot, T_bot + L);
}
module insulating() {
    bottom_wheel_ins();
    top_wheel_ins();
    if (cage) cage_part(0, T_bot);
}

if (part == "all") { insulating(); conductive(); }
else if (part == "insulating") insulating();
else if (part == "conductive") conductive();
else if (part == "preview") { color("Gainsboro") insulating(); color("DimGray") conductive(); }
