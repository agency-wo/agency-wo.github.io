"""The watch.al growth chart (Search Console, 2 June to 30 August 2026), drawn from proof_data.

Moved out of gen_home.py on 2026-12-03 so /seo/ draws the same chart as the homepage. A data
module with no side effects: importing it builds nothing and fetches nothing. The two key labels
come in already filled for the page's language, which is the only thing it used gen_home for.
"""
import l10n
import proof_data


# -- the growth chart -------------------------------------------------------
# Google's own screenshot is still on the page underneath this, and it is still
# blue and purple. This is that same window in the studio's colours, drawn from
# proof_data.DAILY, which .build/trace_proof.py read back out of that very
# screenshot and checked against the 2 published totals before writing.
#
# Each series is scaled onto its published total here rather than in the data
# file, so the shape stays raw on disk and the arithmetic is visible. The
# assert is the point: if the drawing ever stops summing to the figures printed
# directly above it, the build stops instead of shipping a chart that disagrees
# with its own caption.
#
# Axis maxima are Google's: 30 clicks and 2250 impressions. Keeping them means
# the 2 lines sit against each other exactly as they do in the screenshot, so
# the redraw can be held up beside the receipt and match.
#
# Both moved on 2026-08-31 with the third screenshot (they were 24 and 1500).
# Google bands the right axis at 750 and labels the top one "2.3k", which is
# 2250 rounded to two figures, not a fourth band -- the tick labels below say
# what Google's say, so the two charts read the same.
C_MAX, I_MAX = 30.0, 2250.0
VB_W, VB_H = 1240, 396
PL, PR, PT, PB = 60, 1120, 24, 248

# A second geometry for phones, and the reason it is a second GEOMETRY rather
# than the same one scaled: at 350px wide the landscape chart renders 112px tall
# and the clicks curve gets 61px of that, so a quarter's growth from nothing to
# 900 is argued in 61 vertical pixels. Squashing is not the alternative;
# preserveAspectRatio="none" would change the slope, which is the one thing the
# stylesheet's own comment forbids and rightly.
#
# The WIDTH is deliberately identical. Every size in css/main.css is expressed in
# viewBox units against a 1240 box, so keeping 1240 means the axis type, the
# stroke weights and the legend all keep working with no second set of rules.
# Only the height and the plot floor move.
TALL_H, TALL_PB = 920, 640
KEYS = {396: (296, 354), 920: (720, 810)}


# The four dates under the axis, as each language writes a short date.
DATES = {"en": ("2 Jun", "1 Jul", "1 Aug", "30 Aug"), "it": ("2 giu", "1 lug", "1 ago", "30 ago"),
         "sq": ("2 qer", "1 korr", "1 gush", "30 gush")}


def _path(vals, vmax, pb=PB):
    """The series as a path, plotted into a box whose floor is `pb`.

    Taking the floor as an argument is what lets the phone chart be RE-PLOTTED
    rather than stretched: same data, same maths, taller box.
    """
    n = len(vals)
    pts = []
    for d, v in enumerate(vals):
        x = PL + (PR - PL) * d / (n - 1)
        y = pb - (pb - PT) * min(v, vmax) / vmax
        pts.append("%.1f %.1f" % (x, y))
    return "M" + " L".join(pts)


def growth_chart(lang, keys=None):
    daily = proof_data.DAILY
    cs = [c for c, _ in daily]
    ims = [i for _, i in daily]
    # Reconcile the RAW trace against the published totals, and do it BEFORE
    # scaling. Asserting after the scaling proves nothing at all: normalising
    # forces the sum onto the total, so the check can never fail however wrong
    # the data is. This is the version with teeth. 6% is the tracer's own
    # tolerance; it currently lands at 1.6% and 2.1%.
    for got, want, what in ((sum(cs), proof_data.TOTAL_CLICKS, 'clicks'),
                            (sum(ims), proof_data.TOTAL_IMPRESSIONS, 'impressions')):
        off = abs(got - want) / want
        assert off < 0.06, (
            'proof_data %s sum to %.0f against a published %d, %.1f%% out. The '
            'trace no longer reconciles, so the chart would disagree with the '
            'figures printed above it. Rerun .build/trace_proof.py.'
            % (what, got, want, off * 100))

    # The axis check reads the RAW trace, for the same reason the reconcile
    # above does. Normalising lifts every point by the percentage the totals
    # were out, so a scaled peak sitting a fraction above the axis says nothing
    # about the data -- it says the trace came in under its total, which the
    # assert above has already bounded at 6%. The claim worth testing is that
    # the shape read off the screenshot fits the axis read off the SAME
    # screenshot. (On 2026-08-31 the raw peak was 29.50 against an axis of 30
    # and normalisation put it at 30.04; testing the scaled value would have
    # failed the build over a 0.13% artefact of arithmetic.)
    assert max(cs) <= C_MAX and max(ims) <= I_MAX, "a series now exceeds Google's axis"

    kc = proof_data.TOTAL_CLICKS / sum(cs)
    ki = proof_data.TOTAL_IMPRESSIONS / sum(ims)
    cs = [c * kc for c in cs]
    ims = [i * ki for i in ims]

    # Two charts, one series. The phone gets its own geometry rather than the
    # desktop one scaled down: see TALL_H above for why squashing is not on the
    # table. CSS shows exactly one of them.
    # With no keys (2026-12-04, /seo/) the figures beside the chart name the lines,
    # so there is no legend and the box ends under the dates.
    wide_h, tall_h = (VB_H, TALL_H) if keys else (PB + 52, TALL_PB + 90)
    return (_draw(lang, keys, cs, ims, wide_h, PB, "chart-wide") + "\n"
            + _draw(lang, keys, cs, ims, tall_h, TALL_PB, "chart-tall"))


def _draw(lang, keys, cs, ims, vb_h, pb, extra):
    """One chart, drawn into a box `vb_h` tall with its plot floor at `pb`.

    This is the code that used to sit inline in growth_chart. The only change is
    that the box height and the plot floor became arguments, so the phone chart
    is the same drawing in a taller box and not the same drawing squashed.
    """
    rows = []
    add = rows.append
    add(f'            <svg class="chart {extra}" viewBox="0 0 {VB_W} {vb_h}" '
        f'aria-hidden="true" focusable="false">')
    for v in (0, 10, 20, 30):
        y = pb - (pb - PT) * v / C_MAX
        add(f'              <path class="chart-grid" d="M{PL} {y:.1f} H{PR}"/>')
        add(f'              <text class="chart-ax" x="{PL - 12}" y="{y + 6:.1f}" '
            f'text-anchor="end">{l10n.dec(str(v), lang)}</text>')
    for v, label in ((0, "0"), (750, "750"), (1500, "1.5k"), (2250, "2.3k")):
        y = pb - (pb - PT) * v / I_MAX
        add(f'              <text class="chart-ax" x="{PR + 12}" y="{y + 6:.1f}">'
            f'{l10n.dec(label, lang)}</text>')
    add(f'              <path class="chart-impr" pathLength="1" '
        f'd="{_path(ims, I_MAX, pb)}"/>')
    add(f'              <path class="chart-clicks" pathLength="1" '
        f'd="{_path(cs, C_MAX, pb)}"/>')
    # Dates under the floor (2026-12-04, the fresh review: the x-axis said nothing).
    # Days 0, 29, 60 and 89 of the 90 are 2 June, 1 July, 1 August and 30 August.
    ty = pb + (34 if pb == PB else 70)
    for (d, anchor), label in zip(((0, "start"), (29, "middle"), (60, "middle"), (89, "end")), DATES[lang]):
        x = PL + (PR - PL) * d / 89
        add(f'              <text class="chart-ax" x="{x:.1f}" y="{ty}" text-anchor="{anchor}">{label}</text>')
    if not keys:
        add("            </svg>")
        return "\n".join(rows)
    k1, k2 = KEYS[vb_h]
    # Stacked, not side by side. At 390px the viewBox is squeezed to about a
    # quarter, the labels are scaled back up to stay readable, and 2 keys on one
    # row then overlap each other. 2 rows need no media query and no second
    # layout to keep working.
    add(f'              <rect class="key-clicks" x="{PL}" y="{k1}" width="26" height="4"/>')
    add(f'              <text class="chart-key" x="{PL + 38}" y="{k1 + 8}">'
        f'{keys[0]}</text>')
    add(f'              <rect class="key-impr" x="{PL}" y="{k2}" width="26" height="4"/>')
    add(f'              <text class="chart-key" x="{PL + 38}" y="{k2 + 8}">'
        f'{keys[1]}</text>')
    add("            </svg>")
    return "\n".join(rows)
