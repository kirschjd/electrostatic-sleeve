#!/usr/bin/env python3
"""Turn sim/results/sweep/sweep.json into a readable page: build/sweep.html.

Usage: python3 tools/sweep_page.py
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(ROOT, 'sim', 'results', 'sweep', 'sweep.json')))
LEAN_BRAID_HOURS = 5.7
base = next((r for r in rows if r.get('name') == 'braid base' and 'error' not in r), None)
base_vol = base['volume'] if base else None


def order_key(r):
    n = r['name']
    return (0 if n.startswith('braid') else 1, 0 if 'base' in n else 1, n)


rows = sorted(rows, key=order_key)


def cell(v, cls=''):
    return f'<td class="{cls}">{html.escape(str(v))}</td>'


def flag(cond, warn=False):
    return 'bad' if cond else ('warn' if warn else '')


body = []
for r in rows:
    if 'error' in r:
        body.append(f'<tr><th scope="row">{html.escape(r["name"])}</th><td colspan="13" class="bad">error: {html.escape(r["error"])}</td></tr>')
        continue
    hours = f"{LEAN_BRAID_HOURS * r['volume'] / base_vol:.1f}" if base_vol else '?'
    name = r['name'] + ('' if r['converged'] else ' *')
    isbase = 'base' in r['name']
    body.append('<tr class="{}"><th scope="row">{}</th>{}</tr>'.format('base' if isbase else '', html.escape(name), ''.join([
        cell(f"{r['tip_push_N']:.2f}"),
        cell(f"{r['localisation']:.2f}", flag(r['localisation'] > 1.8, r['localisation'] > 1.6)),
        cell('yes' if r['softens'] else 'no', flag(r['softens'])),
        cell(f"{r['twist_deg']:.1f}°", flag(False, abs(r['twist_deg']) > 5)),
        cell(f"×{r['gap_max']:.2f}", flag(r['gap_max'] > 1.5, r['gap_max'] > 1.3)),
        cell(f"×{r['gap_min']:.2f}", flag(r['gap_min'] < 0.6, r['gap_min'] < 0.75)),
        cell(f"{(r['line_min']-1)*100:+.0f} / {(r['line_max']-1)*100:+.0f} %"),
        cell(f"{r['out_of_round']*100:.1f} %", flag(r['out_of_round'] > 0.15, r['out_of_round'] > 0.08)),
        cell(f"{r['tip_dip_mm']:.2f}", flag(r['tip_dip_mm'] > 2, r['tip_dip_mm'] > 1)),
        cell(f"{r['strain_max']*100:.1f} %", flag(r['strain_max'] > 0.5, r['strain_max'] > 0.2)),
        cell(f"{r['squash_N']:.2f}" + (' buckles' if r['squash_buckles'] else ''), flag(r['squash_buckles'])),
        cell(f"{(r['squash_radius_ratio']-1)*100:+.1f} %"),
        cell(f"{r['overhang_deg']:.0f}°", flag(r['overhang_deg'] > 45.5)),
        cell(hours),
    ])))

page = f'''<title>Skeleton Sweep Results</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* Layout: short intro, one wide table that scrolls sideways with the variant names pinned, then a key. */
:root {{ --bg:#f5f6f8; --fg:#1b2330; --muted:#5c6878; --line:#d5dae2; --panel:#ffffff; --baseRow:#eef3fb;
  --bad:#b3372f; --badBg:#fbe9e7; --warn:#8a5a00; --warnBg:#fff4dc; --body: system-ui, -apple-system, "Segoe UI", sans-serif; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#14181f; --fg:#e6eaf0; --muted:#9aa5b4; --line:#323b48; --panel:#1c222b; --baseRow:#1f2a3a;
  --bad:#ff8f86; --badBg:#3a1e1c; --warn:#f0c060; --warnBg:#352a12; color-scheme: dark }} }}
:root[data-theme="dark"] {{ --bg:#14181f; --fg:#e6eaf0; --muted:#9aa5b4; --line:#323b48; --panel:#1c222b; --baseRow:#1f2a3a;
  --bad:#ff8f86; --badBg:#3a1e1c; --warn:#f0c060; --warnBg:#352a12; color-scheme: dark }}
body {{ background:var(--bg); color:var(--fg); font-family:var(--body); font-size:15px; line-height:1.45;
  padding-block:24px 40px; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px)); }}
main {{ max-width:1200px; margin:0 auto; display:flex; flex-direction:column; gap:18px; }}
h1 {{ font-size:1.5rem; margin:0; text-wrap:balance; }} h2 {{ font-size:1.1rem; margin:0; }}
p {{ margin:0; max-width:70ch; }} .lede {{ color:var(--muted); }}
.scroll {{ overflow-x:auto; border:1px solid var(--line); border-radius:8px; background:var(--panel); }}
table {{ border-collapse:separate; border-spacing:0; font-variant-numeric:tabular-nums; min-width:1100px; width:100%; }}
th, td {{ padding:7px 10px; border-bottom:1px solid var(--line); text-align:right; white-space:nowrap; }}
thead th {{ font-size:0.78rem; color:var(--muted); font-weight:600; vertical-align:bottom; white-space:normal; min-width:70px; }}
tbody th, thead th:first-child {{ text-align:left; position:sticky; left:0; background:var(--panel); z-index:1; font-weight:500; min-width:190px; white-space:normal; }}
tr.base th, tr.base td {{ background:var(--baseRow); font-weight:600; }}
td.bad {{ color:var(--bad); background:var(--badBg); font-weight:600; }}
td.warn {{ color:var(--warn); background:var(--warnBg); }}
dl {{ display:grid; grid-template-columns:minmax(0,1fr); gap:8px; margin:0; max-width:80ch; }}
dt {{ font-weight:600; }} dd {{ margin:0 0 4px; color:var(--muted); }}
</style>
<main>
  <header style="display:grid;gap:8px">
    <h1>Skeleton sweep results</h1>
    <p class="lede">Simulated, not measured. Each row changes one setting from the lean braid or lean double (blue rows). Every variant is bent to the goal curvature with its top free to twist, then squashed 10 % along its length. Red marks a likely problem, amber something to watch. The thresholds are Claude's first guesses until prints calibrate them. * = solver did not fully settle on a step.</p>
  </header>
  <div class="scroll"><table>
    <thead><tr>
      <th>Variant</th><th>Push at top to bend (N)</th><th>Evenness (1 = even)</th><th>Gets easier as it bends?</th><th>Twist when bent</th>
      <th>Tip gap, outside of bend</th><th>Tip gap, inside of bend</th><th>Tip line stretch</th><th>Out of round</th><th>Tip dip (mm)</th>
      <th>Peak TPU strain</th><th>Squash 10 % (N)</th><th>Width change when squashed</th><th>Overhang</th><th>Print hours (est.)</th>
    </tr></thead>
    <tbody>{''.join(body)}</tbody>
  </table></div>
  <section style="display:grid;gap:10px">
    <h2>What each column means</h2>
    <dl>
      <dt>Push at top to bend</dt><dd>Sideways force at the top needed to hold the goal bend (30° over 100 mm). Stiffness.</dd>
      <dt>Evenness</dt><dd>Most-bent tenth of the length divided by the average. Smooth curve about 1 to 1.5; a crumple rises past 2.</dd>
      <dt>Gets easier as it bends?</dt><dd>Yes means the force dropped while the bend grew: buckling.</dd>
      <dt>Twist when bent</dt><dd>How far the top turned about the tube's axis on its own. Would wind a spiral film tighter or looser.</dd>
      <dt>Tip gaps</dt><dd>Distance between neighbouring outer arc tips, bent compared with straight. Large on the outside means film spans wider gaps; small on the inside means the surface bunches and film must slide or wrinkle.</dd>
      <dt>Tip line stretch</dt><dd>Change in length along each tip line. A film lying along them must take this up.</dd>
      <dt>Out of round, tip dip</dt><dd>How squashed the cross-section gets, and how far one tip sinks below its neighbours. Both lose film contact.</dd>
      <dt>Peak TPU strain</dt><dd>Largest stretch anywhere in the printed walls. TPU tolerates a lot; this is for durability.</dd>
      <dt>Squash, width change</dt><dd>Force to shorten it 10 %, and how much wider (+) or narrower (−) it gets.</dd>
      <dt>Print hours</dt><dd>Scaled from the sliced lean braid (5.7 h) by wall volume. Rough.</dd>
    </dl>
  </section>
</main>'''
out = os.path.join(ROOT, 'build', 'sweep.html')
open(out, 'w').write(page)
print(out, len(rows), 'rows')
