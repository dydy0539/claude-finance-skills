#!/usr/bin/env python3
"""Operating trend charts for earnings-analysis reports (SKILL.md Step 2b).

Reads <PREFIX>_<PERIOD>_Trend_Data.json and writes a self-contained HTML fragment
(inline SVG + scoped CSS, no scripts, no external assets): one small chart per item,
actual quarters as solid columns, the guided next quarter as a tinted dashed column
with a range whisker, an optional full-year panel (prior FY actual vs FY guide, with
the prior quarter's FY guide midpoint as a diamond), and one-time items drawn as a
hatched band so the recurring trend stays readable.

Usage:
  python3 -I trend_charts.py --data DATA.json --out FRAGMENT.html [--md]
    --md   wrap the fragment in a pandoc raw-HTML fence (```{=html} ... ```) so it can be
           pasted / concatenated straight into the report markdown under the
           "Operating Trend Charts" heading.

JSON schema (values are in `unit` of `currency`; null = not available):
{
  "ticker": "META", "report_period": "Q3 2026",
  "currency": "USD", "unit": "M",                     # unit: K | M | B | T
  "periods": ["Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"],   # oldest -> current
  "guide_period": "Q4 26",                            # label of the guided quarter, or null
  "fy": {"prior_label": "FY25", "guide_label": "FY26"},        # only if any item has FY guidance
  "sources": {"Q3 25": "file name", ...},             # where each period's values come from
  "table_unit": "homes, K",                           # optional: unit label for the data-table header
                                                      #   (default: currency symbol + unit; "NONE" -> unit)
  "items": [{
     "id": "revenue", "label": "Revenue", "basis": "GAAP",
     "role": "revenue" | "bookings" | "profit" | "cost",
     "values":     [..],        # as reported, one per period
     "prior_year": [..],        # optional: same-quarter prior-year value per period (YoY row)
     "one_time":   [..],        # optional: one-time amount INCLUDED in each reported value,
                                #   signed in the line's own direction (cost charge +, profit charge -)
     "guide": {"low": x, "high": y, "mid": z?, "one_time": 0?, "kind": "guide" | "implied",
               "note": "how it was derived / basis"},       # next-quarter guide, optional
     "fy": {"prior_actual": x, "prior_one_time": 0?, "low": x, "high": y, "mid": z?,
            "one_time": 0?, "prior_guide_mid": z?, "note": "..."},   # FY guide, optional
     "notes": ["footnote", ...],
     # optional, for KPI / ratio charts (module-defined grids); omit for ordinary money lines:
     "fmt": "money" | "ratio" | "pct" | "days",   # value labels: money (default, currency+unit),
                                #   ratio "1.7x", pct "18.0%" (values given in percent points), days "218d"
     "decimals": 1,             # optional, ratio / pct / days label precision
     "suffix": "x",             # optional, ratio / days label suffix
     "secondary": "yoy" | "delta" | "margin" | "pct_rev" | "none",   # optional override of the
                                #   role default; delta = change vs prior-year quarter (pts for pct)
     "row_label": "row: ..."    # optional override of the card subtitle's row description
  }]
}
Secondary row: revenue/bookings -> YoY growth; profit -> margin on revenue; cost -> % of revenue,
unless the item sets "secondary". Margins / % of revenue use the item with id "revenue"
(recurring values; guide midpoints for guide columns).
"""
import argparse, html, json, math, sys

# ---- palette (light; the report pages are light-only) -------------------------------
SERIES = '#2a78d6'      # categorical slot 1 (validated reference palette)
SERIES_TINT = '#d5e4f7'
INK = '#1d232b'
INK2 = '#52514e'
MUTED = '#898781'
GRID = '#e1e0d9'
AXIS = '#c3c2b7'
SURFACE = '#ffffff'

UNIT_MULT = {'K': 1e3, 'M': 1e6, 'B': 1e9, 'T': 1e12}
CUR_SYM = {'USD': '$', 'EUR': '€', 'GBP': '£', 'JPY': '¥', 'CNY': '¥', 'RMB': '¥', 'KRW': '₩',
           'TWD': 'NT$', 'HKD': 'HK$', 'CHF': 'CHF ', 'SEK': 'SEK ', 'DKK': 'DKK ', 'INR': '₹',
           'CAD': 'C$', 'AUD': 'A$', 'BRL': 'R$', 'NONE': ''}
SECONDARY = {'revenue': 'YoY', 'bookings': 'YoY', 'profit': 'Margin', 'cost': '% rev'}
ROLE_MODE = {'revenue': 'yoy', 'bookings': 'yoy', 'profit': 'margin', 'cost': 'pct_rev'}
MODE_LABEL = {'yoy': 'YoY', 'delta': 'YoY Δ', 'margin': 'Margin', 'pct_rev': '% rev', 'none': ''}
MODE_ROW = {'yoy': 'row: YoY growth', 'delta': 'row: change vs prior-year quarter',
            'margin': 'row: margin on revenue', 'pct_rev': 'row: % of revenue', 'none': ''}


def sec_mode(item):
    m = item.get('secondary') or ROLE_MODE.get(item.get('role', 'revenue'), 'yoy')
    if m not in MODE_LABEL:
        raise SystemExit(f"item {item.get('id')}: unknown secondary {m!r}")
    return m


def value_fmt(item, fmt):
    """Label formatter for one item: money (default) or a ratio / pct / days KPI."""
    kind = item.get('fmt', 'money')
    if kind == 'money':
        return fmt.money
    d = item.get('decimals', 0 if kind == 'days' else 1)
    suf = item.get('suffix', {'ratio': 'x', 'pct': '%', 'days': 'd'}.get(kind, ''))
    if kind not in ('ratio', 'pct', 'days'):
        raise SystemExit(f"item {item.get('id')}: unknown fmt {kind!r}")

    def f(v):
        if v is None:
            return 'n/a'
        t = f'{abs(v):,.{d}f}{suf}'
        return ('−' + t) if v < 0 else t
    return f


def delta_fmt(item, fmt):
    """Signed change vs prior-year quarter, in the item's own unit (pts for pct)."""
    kind = item.get('fmt', 'money')
    if kind == 'money':
        return lambda x: ('+' if x >= 0 else '−') + fmt.money(abs(x))
    d = item.get('decimals', 0 if kind == 'days' else 1)
    suf = ' pts' if kind == 'pct' else item.get('suffix', {'ratio': 'x', 'days': 'd'}.get(kind, ''))
    return lambda x: ('+' if x >= 0 else '−') + f'{abs(x):,.{d}f}{suf}'

W, H = 400, 272            # viewBox; constant so every card renders text at the same size
W_WIDE = 815               # cards with a full-year panel span two grid columns (same text scale)
PAD_L, PAD_R = 40, 8       # left gutter carries the secondary-row label
TOP = 44                   # room for column headers + value labels (two lines when a one-time band exists)
PLOT_H = 150
XL1 = TOP + PLOT_H + 16    # period label baseline
XL2 = XL1 + 16             # secondary metric baseline
BAR_MAX = 24
FS = 10.5


def esc(s):
    return html.escape(str(s), quote=True)


class Fmt:
    def __init__(self, currency, unit):
        self.sym = CUR_SYM.get((currency or 'USD').upper(), (currency or '') + ' ')
        self.mult = UNIT_MULT.get((unit or 'M').upper(), 1e6)

    def money(self, v):
        if v is None:
            return 'n/a'
        a = v * self.mult
        neg = a < 0
        a = abs(a)
        for s, m in (('T', 1e12), ('B', 1e9), ('M', 1e6), ('K', 1e3)):
            if a >= m:
                x = a / m
                break
        else:
            s, x = '', a
        d = 2 if x < 10 else (1 if x < 100 else 0)
        txt = f'{self.sym}{x:,.{d}f}{s}'
        return ('−' + txt) if neg else txt

    def plain(self, v):
        if v is None:
            return 'n/a'
        d = 0 if abs(v) >= 1000 else (1 if abs(v) >= 10 else 2)
        t = f'{abs(v):,.{d}f}'
        return ('−' + t) if v < 0 else t


def pct(x, signed):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return '—'
    t = f'{abs(x) * 100:.1f}%'
    if t == '0.0%':
        return t
    if signed:
        return ('+' if x >= 0 else '−') + t
    return ('−' + t) if x < 0 else t


def mid_of(g):
    if g is None:
        return None
    if g.get('mid') is not None:
        return g['mid']
    lo, hi = g.get('low'), g.get('high')
    if lo is not None and hi is not None:
        return (lo + hi) / 2
    return lo if lo is not None else hi


def nz(x):
    return 0 if x is None else x


def bar_path(x, w, ya, yb, round_end):
    """Rect from y=ya to y=yb (screen coords, any order); round_end in {'top','bottom',None}."""
    y0, y1 = min(ya, yb), max(ya, yb)
    h = y1 - y0
    if h <= 0.01:
        return f'M{x:.1f},{y0:.1f}h{w:.1f}'
    r = min(4, h / 2, w / 2)
    if round_end == 'top':
        return (f'M{x:.1f},{y1:.1f}V{y0 + r:.1f}Q{x:.1f},{y0:.1f} {x + r:.1f},{y0:.1f}'
                f'H{x + w - r:.1f}Q{x + w:.1f},{y0:.1f} {x + w:.1f},{y0 + r:.1f}V{y1:.1f}Z')
    if round_end == 'bottom':
        return (f'M{x:.1f},{y0:.1f}V{y1 - r:.1f}Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f}'
                f'H{x + w - r:.1f}Q{x + w:.1f},{y1:.1f} {x + w:.1f},{y1 - r:.1f}V{y0:.1f}Z')
    return f'M{x:.1f},{y0:.1f}H{x + w:.1f}V{y1:.1f}H{x:.1f}Z'


def has_fy_guide(item):
    fy = item.get('fy')
    return bool(fy) and any(fy.get(k) is not None for k in ('low', 'high', 'mid'))


def chart_svg(idx, item, data, fmt, rev_item):
    periods = data['periods']
    n = len(periods)
    role = item.get('role', 'revenue')
    vals = item.get('values') or [None] * n
    one = item.get('one_time') or [0] * n
    py = item.get('prior_year')
    g = item.get('guide')
    fy = item.get('fy')
    gp = data.get('guide_period')
    fyl = data.get('fy') or {}
    if len(vals) != n or len(one) != n or (py and len(py) != n):
        raise SystemExit(f"item {item.get('id')}: arrays must have {n} entries (one per period)")

    rec = [None if v is None else v - nz(o) for v, o in zip(vals, one)]
    rev_rec = None
    if rev_item is not None:
        rv, ro = rev_item.get('values'), rev_item.get('one_time') or [0] * n
        rev_rec = [None if v is None else v - nz(o) for v, o in zip(rv, ro)]

    # ---- column model ------------------------------------------------------------------
    cols = []
    for i in range(n):
        cols.append(dict(kind='act', label=periods[i], rep=vals[i], rec=rec[i], panel='q', i=i))
    if g and gp:
        gm = mid_of(g)
        go = nz(g.get('one_time'))
        cols.append(dict(kind='guide', label=gp, rep=gm, rec=None if gm is None else gm - go,
                         lo=g.get('low'), hi=g.get('high'), panel='q', gkind=g.get('kind', 'guide')))
    fycols = []
    # an fy block with no guide values only feeds margin denominators (e.g. prior-FY revenue)
    if fy and not any(fy.get(k) is not None for k in ('low', 'high', 'mid')):
        fy = None
    if fy:
        pa = fy.get('prior_actual')
        fycols.append(dict(kind='act', label=fyl.get('prior_label', 'Prior FY'), rep=pa,
                           rec=None if pa is None else pa - nz(fy.get('prior_one_time')), panel='fy'))
        fm = mid_of(fy)
        fycols.append(dict(kind='guide', label=fyl.get('guide_label', 'FY guide'), rep=fm,
                           rec=None if fm is None else fm - nz(fy.get('one_time')),
                           lo=fy.get('low'), hi=fy.get('high'), panel='fy', gkind='guide',
                           prior_mid=fy.get('prior_guide_mid')))

    # ---- secondary metric --------------------------------------------------------------
    mode = sec_mode(item)
    sec_lbl = MODE_LABEL[mode]
    vf = value_fmt(item, fmt)
    dfmt = delta_fmt(item, fmt)
    rev_g = mid_of(rev_item.get('guide')) if rev_item else None
    rev_fy = rev_item.get('fy') if rev_item else None

    def secondary(c):
        r = c['rec']
        if mode == 'none':
            return ''
        if r is None:
            return '—'
        if mode in ('yoy', 'delta'):
            if c['panel'] == 'fy':
                if mode == 'yoy' and c['kind'] == 'guide' and fycols and fycols[0]['rec']:
                    return pct(r / fycols[0]['rec'] - 1, True)
                return '—'
            if c['kind'] == 'act':
                base = py[c['i']] if py else (rec[c['i'] - 4] if c['i'] - 4 >= 0 else None)
            else:
                base = rec[n - 4] if n - 4 >= 0 else None
            if mode == 'delta':
                return dfmt(r - base) if base is not None else '—'
            return pct(r / base - 1, True) if base else '—'
        # margin / % of revenue
        if c['panel'] == 'fy':
            if not rev_fy:
                return '—'
            if c['kind'] == 'act':
                d = None if rev_fy.get('prior_actual') is None else rev_fy['prior_actual'] - nz(rev_fy.get('prior_one_time'))
            else:
                d = mid_of(rev_fy)
        elif c['kind'] == 'act':
            d = rev_rec[c['i']] if rev_rec else None
        else:
            d = rev_g
        return pct(r / d, False) if d else '—'

    # ---- geometry ----------------------------------------------------------------------
    nq, nf = len(cols), len(fycols)
    gap = 18 if nf else 0
    Wc = W_WIDE if nf else W
    usable = Wc - PAD_L - PAD_R - gap
    slot = usable / (nq + nf)
    bw = min(BAR_MAX, slot * 0.52)
    xq0 = PAD_L
    xf0 = PAD_L + nq * slot + gap

    def extent(cs):
        lo, hi = 0.0, 0.0
        for c in cs:
            for v in (c.get('rep'), c.get('rec'), c.get('lo'), c.get('hi'), c.get('prior_mid')):
                if v is not None:
                    lo, hi = min(lo, v), max(hi, v)
        if hi == lo:
            hi = lo + 1
        span = hi - lo
        return lo - (0.10 * span if lo < 0 else 0), hi + (0.04 * span if hi > 0 else 0)

    def scaler(lo, hi):
        return lambda v: TOP + PLOT_H * (hi - v) / (hi - lo)

    yq = scaler(*extent(cols))
    yf = scaler(*extent(fycols)) if nf else None

    out = []
    pid = f'tc-hatch-{idx}'
    out.append(f'<svg class="tc-svg" viewBox="0 0 {Wc} {H}" role="img" aria-label="{esc(item["label"])} trend chart">')
    out.append(f'<defs><pattern id="{pid}" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)">'
               f'<rect width="5" height="5" fill="{SERIES_TINT}"/><line x1="0" y1="0" x2="0" y2="5" stroke="{SERIES}" stroke-width="1.6"/></pattern></defs>')

    def panel(cs, x0, y):
        # baseline at zero
        zx1 = x0 + 4
        zx2 = x0 + len(cs) * slot - 4
        out.append(f'<line x1="{zx1:.1f}" y1="{y(0):.1f}" x2="{zx2:.1f}" y2="{y(0):.1f}" stroke="{AXIS}" stroke-width="1"/>')
        for k, c in enumerate(cs):
            cx = x0 + (k + 0.5) * slot
            bx = cx - bw / 2
            rep, rc = c['rep'], c['rec']
            tip = [f"{c['label']}{' guide' if c['kind'] == 'guide' else ''} · {item['label']}"]
            if rc is None:
                out.append(f'<text x="{cx:.1f}" y="{y(0) - 4:.1f}" text-anchor="middle" class="tc-na">n/a</text>')
            else:
                guide = c['kind'] == 'guide'
                # an item too small to change the printed figure is not drawn (it stays in the notes and data table)
                same = (rep is None) or (abs(rep - rc) < 1e-9) or vf(rep) == vf(rc)
                if same:
                    segs = [(0, rc, 'solid')]
                elif (rep >= 0) == (rc >= 0):
                    near, far = (rep, rc) if abs(rep) < abs(rc) else (rc, rep)
                    segs = [(0, near, 'solid'), (near, far, 'hatch')]
                else:
                    segs = [(0, rep, 'solid'), (0, rc, 'hatch')]
                ends = [v for v in (rep, rc) if v is not None]
                for a, b, kind in segs:
                    if abs(b - a) < 1e-12:
                        continue
                    far = b if abs(b) >= abs(a) else a
                    # round the data-end of whichever segment reaches furthest on its side of zero
                    is_outer = all(abs(far) >= abs(v) - 1e-9 for v in ends if (v >= 0) == (far >= 0))
                    rnd = ('top' if far >= 0 else 'bottom') if is_outer else None
                    d = bar_path(bx, bw, y(a), y(b), rnd)
                    if kind == 'hatch':
                        out.append(f'<path d="{d}" fill="url(#{pid})" class="tc-mark"/>')
                    elif guide:
                        out.append(f'<path d="{d}" fill="{SERIES_TINT}" stroke="{SERIES}" stroke-width="1.3" stroke-dasharray="3 2" class="tc-mark"/>')
                    else:
                        out.append(f'<path d="{d}" fill="{SERIES}" class="tc-mark"/>')
                top_v = max([v for v in (rc, rep, c.get('hi')) if v is not None] + [0])
                bot_v = min([v for v in (rc, rep, c.get('lo')) if v is not None] + [0])
                if guide and c.get('lo') is not None and c.get('hi') is not None and c['lo'] != c['hi']:
                    yl, yh = y(c['lo']), y(c['hi'])
                    out.append(f'<path d="M{cx:.1f},{yl:.1f}V{yh:.1f}M{cx - 5:.1f},{yl:.1f}h10M{cx - 5:.1f},{yh:.1f}h10" '
                               f'stroke="{INK2}" stroke-width="1.4" fill="none"/>')
                if guide and c.get('prior_mid') is not None:
                    pm = y(c['prior_mid'])
                    px = cx + bw / 2 + 7
                    out.append(f'<path d="M{px:.1f},{pm - 4.5:.1f}l4.5,4.5l-4.5,4.5l-4.5,-4.5Z" fill="{INK2}" stroke="{SURFACE}" stroke-width="1.5"/>')
                    tip.append(f"prior quarter's FY guide midpoint {vf(c['prior_mid'])}")
                lab = vf(rc)
                rep_lab = None if same else 'rep. ' + vf(rep)
                if rc >= 0:
                    ty = y(top_v) - 5
                    out.append(f'<text x="{cx:.1f}" y="{ty:.1f}" text-anchor="middle" class="tc-val">{esc(lab)}</text>')
                    if rep_lab:
                        out.append(f'<text x="{cx:.1f}" y="{ty - 11:.1f}" text-anchor="middle" class="tc-rep">{esc(rep_lab)}</text>')
                else:
                    ty = y(bot_v) + 12
                    out.append(f'<text x="{cx:.1f}" y="{ty:.1f}" text-anchor="middle" class="tc-val">{esc(lab)}</text>')
                    if rep_lab:
                        out.append(f'<text x="{cx:.1f}" y="{ty + 11:.1f}" text-anchor="middle" class="tc-rep">{esc(rep_lab)}</text>')
                if guide:
                    if c.get('lo') is not None and c.get('hi') is not None and c['lo'] != c['hi']:
                        tip.append(f"range {vf(c['lo'])}–{vf(c['hi'])}, midpoint {vf(rep)}")
                    else:
                        tip.append(f"point guide {vf(rep)}")
                    if c.get('gkind') == 'implied':
                        tip.append('implied (derived), not a direct guide')
                else:
                    tip.append(vf(rep) + (' reported' if not same else ''))
                if not same:
                    tip.append(f"{vf(rc)} ex one-time ({vf(rep - rc)} one-time, hatched)")
                if sec_lbl:
                    tip.append(f"{sec_lbl}: {secondary(c)}")
            # hit area + tooltip
            out.append(f'<rect x="{x0 + k * slot:.1f}" y="{TOP - 30}" width="{slot:.1f}" height="{PLOT_H + 36}" fill="transparent">'
                       f'<title>{esc(" · ".join(tip))}</title></rect>')
            cls = 'tc-xl tc-xg' if c['kind'] == 'guide' else 'tc-xl'
            out.append(f'<text x="{cx:.1f}" y="{XL1}" text-anchor="middle" class="{cls}">{esc(c["label"])}</text>')
            out.append(f'<text x="{cx:.1f}" y="{XL2}" text-anchor="middle" class="tc-sec">{esc(secondary(c))}</text>')

    panel(cols, xq0, yq)
    # column header over the guide column(s)
    if cols and cols[-1]['kind'] == 'guide':
        gx = xq0 + (nq - 0.5) * slot
        word = 'implied' if cols[-1].get('gkind') == 'implied' else 'guide'
        out.append(f'<text x="{gx:.1f}" y="11" text-anchor="middle" class="tc-hdr">{word}</text>')
        sx = xq0 + (nq - 1) * slot
        out.append(f'<line x1="{sx:.1f}" y1="16" x2="{sx:.1f}" y2="{TOP + PLOT_H:.1f}" stroke="{GRID}" stroke-width="1"/>')
    if nf:
        dx = xf0 - gap / 2
        out.append(f'<line x1="{dx:.1f}" y1="4" x2="{dx:.1f}" y2="{XL2:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        out.append(f'<text x="{xf0 + nf * slot / 2:.1f}" y="11" text-anchor="middle" class="tc-hdr">full year</text>')
        panel(fycols, xf0, yf)
    out.append(f'<text x="4" y="{XL2}" class="tc-sl">{esc(sec_lbl)}</text>')
    out.append('</svg>')
    return '\n'.join(out), cols, fycols, secondary


CSS = f"""<style>
.tc-root{{margin:.6rem 0 1.2rem}}
.tc-key{{display:flex;flex-wrap:wrap;gap:.35rem 1.1rem;align-items:center;font-size:.78rem;color:{INK2};margin:.2rem 0 .7rem}}
.tc-key span{{display:inline-flex;align-items:center;gap:.35rem}}
.tc-key svg{{width:22px;height:12px;flex:none}}
.tc-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px}}
.tc-grid{{grid-auto-flow:row dense}}
.tc-card{{border:1px solid #e3e7ec;border-radius:8px;padding:10px 12px 8px;background:{SURFACE};min-width:0}}
@media (min-width:1100px){{.tc-wide{{grid-column:span 2}}}}
@media (max-width:1099px){{.tc-wide .tc-sv{{overflow-x:auto}} .tc-wide .tc-svg{{min-width:680px}}}}
.tc-title{{font-weight:650;font-size:.92rem;color:{INK};line-height:1.25}}
.tc-sub{{font-size:.76rem;color:{MUTED};margin:.05rem 0 .2rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.tc-rep{{font-size:{FS - 1}px;fill:{MUTED};font-variant-numeric:tabular-nums}}
.tc-svg{{display:block;width:100%;height:auto;font-family:inherit;overflow:visible}}
.tc-svg text{{font-family:inherit}}
.tc-val{{font-size:{FS}px;fill:{INK};font-weight:600;font-variant-numeric:tabular-nums}}
.tc-xl{{font-size:{FS}px;fill:{INK2}}}
.tc-xg{{font-style:italic}}
.tc-sec{{font-size:{FS - 0.5}px;fill:{INK2};font-variant-numeric:tabular-nums}}
.tc-sl{{font-size:{FS - 1}px;fill:{MUTED}}}
.tc-hdr{{font-size:{FS - 1.5}px;fill:{MUTED};letter-spacing:.06em;text-transform:uppercase}}
.tc-na{{font-size:{FS - 1}px;fill:{MUTED}}}
.tc-mark{{transition:opacity .12s}}
.tc-svg rect:hover + text, .tc-mark:hover{{opacity:.8}}
.tc-notes{{margin:.25rem 0 0;padding-left:1rem;font-size:.74rem;color:{INK2};line-height:1.4}}
.tc-notes li{{margin:.1rem 0}}
.tc-src{{font-size:.74rem;color:{INK2};margin:.6rem 0 0;line-height:1.45}}
.tc-root details{{margin:.6rem 0 0;font-size:.8rem}}
.tc-root summary{{cursor:pointer;color:{INK2}}}
</style>"""


def key_svg(kind, idx):
    if kind == 'act':
        return f'<svg viewBox="0 0 22 12"><rect x="5" y="1" width="12" height="10" rx="2" fill="{SERIES}"/></svg>'
    if kind == 'guide':
        return (f'<svg viewBox="0 0 22 12"><rect x="5" y="2" width="12" height="9" rx="2" fill="{SERIES_TINT}" stroke="{SERIES}" '
                f'stroke-width="1.2" stroke-dasharray="3 2"/><path d="M11,0V12M8,0.6h6M8,11.4h6" stroke="{INK2}" stroke-width="1.2"/></svg>')
    if kind == 'hatch':
        return (f'<svg viewBox="0 0 22 12"><defs><pattern id="tc-kh" patternUnits="userSpaceOnUse" width="5" height="5" '
                f'patternTransform="rotate(45)"><rect width="5" height="5" fill="{SERIES_TINT}"/><line x1="0" y1="0" x2="0" y2="5" '
                f'stroke="{SERIES}" stroke-width="1.6"/></pattern></defs><rect x="5" y="1" width="12" height="10" rx="2" fill="url(#tc-kh)"/></svg>')
    if kind == 'diamond':
        return f'<svg viewBox="0 0 22 12"><path d="M11,1.5l4.5,4.5l-4.5,4.5l-4.5,-4.5Z" fill="{INK2}"/></svg>'
    return ''


def render(data):
    fmt = Fmt(data.get('currency', 'USD'), data.get('unit', 'M'))
    items = data['items']
    rev_item = next((it for it in items if it.get('id') == 'revenue'), None)
    used = {'act'}
    cards, table_rows = [], []
    for idx, it in enumerate(items):
        if it.get('guide') and data.get('guide_period'):
            used.add('guide')
        if has_fy_guide(it):
            used.add('guide')
            if it['fy'].get('prior_guide_mid') is not None:
                used.add('diamond')
        if any(nz(x) for x in (it.get('one_time') or [])) or nz((it.get('guide') or {}).get('one_time')) \
                or nz((it.get('fy') or {}).get('one_time')) or nz((it.get('fy') or {}).get('prior_one_time')):
            used.add('hatch')
        svg, cols, fycols, secondary = chart_svg(idx, it, data, fmt, rev_item)
        sub = [it.get('basis', '')]
        sub.append(it.get('row_label', MODE_ROW[sec_mode(it)]))
        vf = value_fmt(it, fmt)
        notes = list(it.get('notes') or [])
        g = it.get('guide')
        if g and data.get('guide_period'):
            gm = mid_of(g)
            rng = (f"{vf(g['low'])}–{vf(g['high'])} (midpoint {vf(gm)})"
                   if g.get('low') is not None and g.get('high') is not None and g['low'] != g['high'] else vf(gm))
            word = 'Implied' if g.get('kind') == 'implied' else 'Guide'
            notes.insert(0, f"{word} {data['guide_period']}: {rng}" + (f" — {g['note']}" if g.get('note') else ''))
        fy = it.get('fy') if has_fy_guide(it) else None
        if fy:
            fl = data.get('fy') or {}
            fm = mid_of(fy)
            if fy.get('low') is not None and fy.get('high') is not None and fy['low'] != fy['high']:
                s = f"{fl.get('guide_label', 'FY')} guide: {vf(fy['low'])}–{vf(fy['high'])} (midpoint {vf(fm)})"
            else:
                s = f"{fl.get('guide_label', 'FY')} guide: {vf(fm)}"
            if fy.get('prior_guide_mid') is not None:
                ch = fm - fy['prior_guide_mid']
                s += f"; prior quarter's midpoint {vf(fy['prior_guide_mid'])} ({'+' if ch >= 0 else '−'}{vf(abs(ch))})"
            if fy.get('note'):
                s += f" — {fy['note']}"
            notes.insert(1 if g else 0, s)
        li = ''.join(f'<li>{esc(x)}</li>' for x in notes)
        subtxt = " · ".join(x for x in sub if x)
        wide = ' tc-wide' if has_fy_guide(it) else ''
        cards.append(f'<div class="tc-card{wide}"><div class="tc-title">{esc(it["label"])}</div>'
                     f'<div class="tc-sub" title="{esc(subtxt)}">{esc(subtxt)}</div><div class="tc-sv">{svg}</div>'
                     + (f'<ul class="tc-notes">{li}</ul>' if li else '') + '</div>')
        # data-table rows (as reported, in the JSON unit); keyed by column so one table holds every item
        def cell_txt(c):
            if c['kind'] == 'guide' and c.get('lo') is not None and c.get('hi') is not None and c['lo'] != c['hi']:
                return f"{fmt.plain(c['lo'])}–{fmt.plain(c['hi'])}" + (' (implied)' if c.get('gkind') == 'implied' else '')
            return fmt.plain(c['rep']) + (' (implied)' if c.get('gkind') == 'implied' else '')
        allc = cols + fycols
        row = {(c['panel'], c['kind'], c['label']): cell_txt(c) for c in allc}
        table_rows.append((it['label'] + (f" — {it['basis']}" if it.get('basis') else ''), row))
        ot = {(c['panel'], c['kind'], c['label']): fmt.plain(c['rep'] - c['rec']) for c in allc
              if c['rep'] is not None and c['rec'] is not None and abs(c['rep'] - c['rec']) > 1e-9}
        if ot:
            table_rows.append(('of which one-time (hatched)', ot))
    key = []
    labels = {'act': 'Actual', 'guide': 'Guidance midpoint (whisker = guided range)',
              'hatch': 'One-time item (per 3c-2) — the bar label is the recurring value',
              'diamond': "Prior quarter's FY guide midpoint"}
    for k in ('act', 'guide', 'hatch', 'diamond'):
        if k in used:
            key.append(f'<span>{key_svg(k, 0)}{esc(labels[k])}</span>')
    # data table: one table, P&L order, union of all columns
    colkeys = [('q', 'act', p) for p in data['periods']]
    if data.get('guide_period') and any(it.get('guide') for it in items):
        colkeys.append(('q', 'guide', data['guide_period']))
    fl = data.get('fy') or {}
    if any(has_fy_guide(it) for it in items):
        colkeys += [('fy', 'act', fl.get('prior_label', 'Prior FY')), ('fy', 'guide', fl.get('guide_label', 'FY guide'))]
    hdr = ''.join(f'<th>{esc(l + (" guide" if k == "guide" else ""))}</th>' for pnl, k, l in colkeys)
    body = ''.join('<tr><td>' + esc(lbl) + '</td>' + ''.join(f'<td>{esc(r.get(ck, "—"))}</td>' for ck in colkeys) + '</tr>'
                   for lbl, r in table_rows)
    cur = (data.get('currency') or '').upper()
    tunit = data.get('table_unit') or ((fmt.sym.strip() or ('' if cur == 'NONE' else cur)) + data.get('unit', 'M'))
    tables = [f'<table><thead><tr><th>Item ({esc(tunit)}, as reported)</th>'
              f'{hdr}</tr></thead><tbody>{body}</tbody></table>']
    src = data.get('sources') or {}
    src_html = ''
    if src:
        src_html = '<p class="tc-src"><strong>Sources:</strong> ' + '; '.join(
            f'{esc(k)} — {esc(v)}' for k, v in src.items()) + '</p>'
    parts = [CSS, '<div class="tc-root">', '<div class="tc-key">' + ''.join(key) + '</div>',
             '<div class="tc-grid">', *cards, '</div>', src_html,
             '<details><summary>Chart data (as reported; one-time items listed under their line)</summary>', *tables, '</details>', '</div>']
    return '\n'.join(p for p in parts if p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--md', action='store_true', help='wrap in a pandoc raw-HTML fence')
    a = ap.parse_args()
    data = json.load(open(a.data, encoding='utf-8'))
    frag = render(data)
    # guard rails for the report build (build.py badge regexes, heading counter)
    for bad in ('[+]', '[-]', '[~]', '[neu', '[pos:', '[mid:', '[neg:'):
        if bad in frag:
            sys.exit(f'fragment contains build token {bad!r} — rename the label')
    if any(l.lstrip().startswith('#') for l in frag.split('\n')):
        sys.exit('fragment has a line starting with "#" — the report build would count it as a heading')
    if a.md:
        frag = '```{=html}\n' + frag + '\n```\n'
    open(a.out, 'w', encoding='utf-8').write(frag)
    print(f'wrote {a.out}: {len(data["items"])} charts, {len(frag):,} bytes')


if __name__ == '__main__':
    main()
