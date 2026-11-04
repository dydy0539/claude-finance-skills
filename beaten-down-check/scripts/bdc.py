#!/usr/bin/env python3
"""BDC (Beaten-Down Check) calculator and HTML report builder.

Usage
  python bdc.py skeleton                         # print a JSON skeleton for the hand-written parts
  python bdc.py calc  part1.json [part2.json ...] # merge parts, print every computed number
  python bdc.py build part1.json [part2.json ...] -o BDC_TICKER_YYYY-MM-DD.html

Parts are deep-merged in the order given (later files win), so each research helper can write its
own file. The "ms" key holds the output of scripts/ms_extract.js unchanged. Everything numeric that
can be derived (returns table, peer medians, attribution, valuation bands, forward P/E, premiums,
estimate-vs-multiple split, IOMA) is computed here; the JSON only carries raw inputs and prose.
Prose fields accept plain text with **bold**; HTML is escaped.
"""
import html, json, math, re, statistics, sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "report-template.html"
MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                       "august", "september", "october", "november", "december"], 1)}
WINDOWS = ["1M", "3M", "6M", "YTD", "1Y"]

# ---------------------------------------------------------------- helpers
CONCAT = {"primary", "secondary", "open_questions", "notes", "extra_returns", "analyst_actions"}

def deep_merge(a, b):
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(a.get(k), dict):
            deep_merge(a[k], v)
        elif k in CONCAT and isinstance(v, list) and isinstance(a.get(k), list):
            a[k] = a[k] + [x for x in v if x not in a[k]]   # several helpers add to these lists
        else:
            a[k] = v
    return a

def load(paths):
    data = {}
    for p in paths:
        deep_merge(data, json.loads(Path(p).read_text()))
    return data

def ok(x):
    return isinstance(x, (int, float)) and not (isinstance(x, float) and math.isnan(x))

def median(xs):
    xs = [x for x in xs if ok(x)]
    return statistics.median(xs) if xs else None

def pct(x, signed=True, d=1):
    if not ok(x):
        return "—"
    s = f"{abs(x) * 100:.{d}f}%"
    return ("−" if x < 0 else ("+" if signed and x > 0 else "")) + s

def pp(x):
    if not ok(x):
        return "—"
    return ("−" if x < 0 else "+") + f"{abs(x) * 100:.1f} pp"

def mult(x):
    if not ok(x):
        return "N/M"
    return f"{x:.1f}×" if abs(x) >= 10 else f"{x:.2f}×"

def esc(s):
    return html.escape(str(s if s is not None else ""), quote=False)

def md(s):
    """Escape, then allow **bold**, *italic*, "- " bullet lines and line breaks."""
    t = esc(s)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    out, items = [], []
    for line in t.split("\n"):
        if line.startswith("- "):
            items.append(f"<li>{line[2:]}</li>")
            continue
        if items:
            out.append("<ul>" + "".join(items) + "</ul>")
            items = []
        out.append(line)
    if items:
        out.append("<ul>" + "".join(items) + "</ul>")
    return re.sub(r"(<br>)*(</?ul>)(<br>)*", r"\2", "<br>".join(out))

def cls_sign(x):
    return "neg" if ok(x) and x < 0 else ("pos" if ok(x) and x > 0 else "")

def report_date(meta):
    s = meta.get("report_date") or date.today().isoformat()
    return datetime.strptime(s[:10], "%Y-%m-%d").date()

# ---------------------------------------------------------------- valuation math
def current_index(val, price):
    """MarketScreener's current-FY column is the first one priced at today's price."""
    refs = val.get("REF_PRICE") or []
    for i, r in enumerate(refs):
        if ok(r) and ok(price) and abs(r - price) / price < 0.005:
            return i
    return None

def series_at(val, key, i):
    s = val.get(key) or []
    return s[i] if 0 <= i < len(s) and ok(s[i]) else None

def company_valuation(item, rdate, band_years):
    val, price = item.get("val") or {}, item.get("price")
    if not val or not ok(price):
        return None
    cur = current_index(val, price)
    if cur is None:
        return {"error": "could not locate current-FY column (REF_PRICE ≠ price)"}
    years = val["years"]
    hist = list(range(max(0, cur - band_years), cur))
    out = {"current_fy": years[cur], "last_fy": years[cur - 1] if cur > 0 else None, "metrics": {}}

    # NTM weight: share of the current fiscal year still ahead
    fy_m = MONTHS.get((val.get("fy_end") or "december").lower(), 12)
    fy_end = date(years[cur], fy_m, 28)
    f = max(0.0, min(1.0, (fy_end - rdate).days / 365.0))
    eps_c, eps_n = series_at(val, "EPS", cur), series_at(val, "EPS", cur + 1)
    ntm = (f * eps_c + (1 - f) * eps_n) if ok(eps_c) and ok(eps_n) else eps_c
    out["ntm_weight_current_fy"] = round(f, 2)
    eps_last = series_at(val, "EPS", cur - 1)

    def hist_series(key):
        return {years[i]: series_at(val, key, i) for i in hist}

    fwd_hist = {}
    for i in hist:  # hindsight forward P/E: year-end price ÷ next FY EPS
        p, e = series_at(val, "REF_PRICE", i), series_at(val, "EPS", i + 1)
        fwd_hist[years[i]] = p / e if ok(p) and ok(e) and e > 0 else None

    defs = [
        ("P/B", series_at(val, "PBR", cur), hist_series("PBR")),
        ("P/E (last FY)", price / eps_last if ok(eps_last) and eps_last > 0 else None, hist_series("PE")),
        ("Fwd P/E (NTM)", price / ntm if ok(ntm) and ntm > 0 else None, fwd_hist),
        ("P/S", series_at(val, "PS", cur), hist_series("PS")),
        ("EV/EBITDA", series_at(val, "EV_EBITDA", cur), hist_series("EV_EBITDA")),
    ]
    for name, now, h in defs:
        pts = [v for v in h.values() if ok(v) and v > 0]
        m = {"now": now, "hist": h, "last_ye": h.get(years[cur - 1]) if cur > 0 else None}
        if pts:
            lo, hi, med = min(pts), max(pts), statistics.median(pts)
            m.update(lo=lo, hi=hi, med=med, lo_year=[y for y, v in h.items() if v == lo][0])
            if ok(now) and now > 0:
                m["pos"] = max(0.0, min(1.0, (now - lo) / (hi - lo))) if hi > lo else 0.5
                m["label"] = ("below 5y low" if now < lo else "above 5y high" if now > hi else
                              "bottom of band" if m["pos"] < 0.2 else "lower half" if m["pos"] < 0.5 else
                              "upper half" if m["pos"] < 0.8 else "top of band")
                m["vs_med"] = now / med - 1
                if ok(m["last_ye"]) and m["last_ye"] > 0:
                    m["vs_last_ye"] = now / m["last_ye"] - 1
        out["metrics"][name] = m
    return out

# ---------------------------------------------------------------- main computation
def compute(d):
    meta = d.setdefault("meta", {})
    rdate = report_date(meta)
    band_years = int(meta.get("band_years", 5))
    items = (d.get("ms") or {}).get("items", []) + d.get("extra_returns", [])
    subj = next((i for i in items if i.get("role") == "subject"), None)
    peers = [i for i in items if i.get("role") == "peer"]
    market = next((i for i in items if i.get("role") == "market"), None)
    sector = next((i for i in items if i.get("role") == "sector" and i.get("perf")), None)
    c = {"warnings": []}
    if not subj:
        c["warnings"].append("no subject in ms.items")
        return c

    # returns
    c["peer_median_perf"] = {w: median([(p.get("perf") or {}).get(w) for p in peers]) for w in WINDOWS}
    hi = (subj.get("range_1y") or [None, None])[1]
    c["from_1y_high"] = subj["price"] / hi - 1 if ok(hi) and ok(subj.get("price")) else None

    # attribution
    att = d.get("attribution") or {}
    w = att.get("window", "1Y")
    bench_kind = att.get("benchmark") or ("sector" if sector else "peer_median")
    m_ret = ((market or {}).get("perf") or {}).get(w)
    s_ret = (sector.get("perf") or {}).get(w) if bench_kind == "sector" and sector else c["peer_median_perf"].get(w)
    t_ret = (subj.get("perf") or {}).get(w)
    if all(ok(x) for x in (m_ret, s_ret, t_ret)):
        comp = t_ret - s_ret
        share = comp / t_ret if t_ret < 0 and comp < 0 else (0.0 if t_ret < 0 else None)
        c["attribution"] = {"window": w, "benchmark": "sector ETF/index" if bench_kind == "sector" else "peer median",
                            "market": m_ret, "sector": s_ret - m_ret, "company": comp, "total": t_ret,
                            "company_share": share,
                            "suggested": None if share is None else ("Sector-driven" if share < 1 / 3 else
                                         "Company-specific" if share > 2 / 3 else "Mixed")}
    else:
        c["warnings"].append(f"attribution window {w}: missing market/benchmark/subject return")

    # valuation
    c["val"] = {"subject": company_valuation(subj, rdate, band_years)}
    c["val"]["peers"] = {p.get("name") or p["q"]: company_valuation(p, rdate, band_years) for p in peers}
    sv = c["val"]["subject"] or {}
    if "metrics" in sv:
        rel = {}
        for name, m in sv["metrics"].items():
            pv = [v["metrics"][name] for v in c["val"]["peers"].values() if v and "metrics" in v]
            pmed_now = median([x["now"] for x in pv if ok(x["now"]) and x["now"] > 0])
            prem_hist = []
            for y, sval in m["hist"].items():
                pm = median([x["hist"].get(y) for x in pv if ok(x["hist"].get(y)) and x["hist"].get(y) > 0])
                if ok(sval) and sval > 0 and ok(pm):
                    prem_hist.append(sval / pm - 1)
            rel[name] = {"peer_median": pmed_now,
                         "prem_now": m["now"] / pmed_now - 1 if ok(m["now"]) and m["now"] > 0 and ok(pmed_now) else None,
                         "prem_avg": statistics.mean(prem_hist) if prem_hist else None, "n_years": len(prem_hist)}
        c["val"]["relative"] = rel
        st = ((subj.get("val") or {}).get("sector_table") or {}).get("rows") or []
        avg = next((r for r in st if str(r[0]).lower() == "average"), None)
        if avg:
            c["val"]["ms_sector_avg"] = {"PE": avg[1], "EV_SALES": avg[2], "EV_EBITDA": avg[3],
                                         "members": [r[0] for r in st if "average" not in str(r[0]).lower()]}
    else:
        c["warnings"].append("subject valuation missing: " + str(sv.get("error", "no val block")))

    # estimate cuts vs de-rating
    est = d.get("estimates")
    if est and all(ok(est.get(k, {}).get(f)) and est[k][f] > 0 for k in ("then", "now") for f in ("price", "estimate")):
        t, n = est["then"], est["now"]
        de, dp = n["estimate"] / t["estimate"] - 1, n["price"] / t["price"] - 1
        dm = (n["price"] / n["estimate"]) / (t["price"] / t["estimate"]) - 1
        lp = math.log(1 + dp)
        c["estimates"] = {"d_est": de, "d_mult": dm, "d_price": dp,
                          "mult_then": t["price"] / t["estimate"], "mult_now": n["price"] / n["estimate"],
                          "est_share": math.log(1 + de) / lp if lp else None,
                          "mult_share": math.log(1 + dm) / lp if lp else None}

    # IOMA
    io = (d.get("execution") or {}).get("ioma")
    if io and all(ok(io.get(k)) for k in ("adj_oi_now", "adj_oi_prior", "rev_now", "rev_prior")):
        dr = io["rev_now"] - io["rev_prior"]
        c["ioma"] = (io["adj_oi_now"] - io["adj_oi_prior"]) / dr if dr else None
    return c

# ---------------------------------------------------------------- calc printout
def print_calc(d, c):
    out = []
    subj = next((i for i in d.get("ms", {}).get("items", []) if i.get("role") == "subject"), {})
    out.append(f"SUBJECT {subj.get('q')} price {subj.get('price')} {subj.get('ccy')} ({subj.get('quote_time')})")
    out.append(f"from 1Y high: {pct(c.get('from_1y_high'))}   1Y range {subj.get('range_1y')}")
    out.append("RETURNS " + " | ".join(f"{w} {pct((subj.get('perf') or {}).get(w))}" for w in WINDOWS))
    out.append("PEER MEDIAN " + " | ".join(f"{w} {pct(c['peer_median_perf'].get(w))}" for w in WINDOWS))
    a = c.get("attribution")
    if a:
        cs = f"{a['company_share']:.0%}" if ok(a.get("company_share")) else "n/a"
        out.append(f"ATTRIBUTION {a['window']} vs {a['benchmark']}: market {pct(a['market'])}, sector {pp(a['sector'])}, "
                   f"company {pp(a['company'])}, total {pct(a['total'])}; company share {cs} → suggested {a['suggested']}")
    sv = c.get("val", {}).get("subject") or {}
    if "metrics" in sv:
        out.append(f"VALUATION current FY {sv['current_fy']} (NTM weight on current FY {sv['ntm_weight_current_fy']})")
        for n, m in sv["metrics"].items():
            r = c["val"]["relative"].get(n, {})
            out.append(f"  {n:14s} now {mult(m['now'])}  last YE {mult(m.get('last_ye'))}  band {mult(m.get('lo'))}–{mult(m.get('med'))}–{mult(m.get('hi'))}"
                       f"  [{m.get('label', '—')}, vs med {pct(m.get('vs_med'))}]  peers {mult(r.get('peer_median'))}  prem now {pct(r.get('prem_now'))}"
                       f"  {r.get('n_years', 0)}y avg prem {pct(r.get('prem_avg'))}")
        sa = c["val"].get("ms_sector_avg")
        if sa:
            out.append(f"  MarketScreener sector avg: P/E {mult(sa['PE'])}, EV/Sales {mult(sa['EV_SALES'])}, EV/EBITDA {mult(sa['EV_EBITDA'])}")
    if c.get("estimates"):
        e = c["estimates"]
        out.append(f"ESTIMATES Δest {pct(e['d_est'])}, Δmultiple {pct(e['d_mult'])} ({mult(e['mult_then'])}→{mult(e['mult_now'])}), Δprice {pct(e['d_price'])};"
                   f" log share est {e['est_share']:.0%} / multiple {e['mult_share']:.0%}")
    if ok(c.get("ioma")):
        out.append(f"IOMA {c['ioma']:.1%}")
    for w in c["warnings"]:
        out.append("WARNING " + w)
    print("\n".join(out))

# ---------------------------------------------------------------- rendering
def table(head, rows, num_cols=(), row_classes=None):
    th = "".join(f'<th class="num">{h}</th>' if i in num_cols else f"<th>{h}</th>" for i, h in enumerate(head))
    body = []
    for ri, r in enumerate(rows):
        rc = f' class="{row_classes[ri]}"' if row_classes and row_classes[ri] else ""
        tds = "".join(f'<td class="num">{v}</td>' if i in num_cols else f"<td>{v}</td>" for i, v in enumerate(r))
        body.append(f"<tr{rc}>{tds}</tr>")
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'

def pill(kind, text):
    return f'<span class="pill {kind}">{esc(text)}</span>'

SIG = {"g": ("g", "Green"), "y": ("y", "Yellow"), "r": ("r", "Red"), "green": ("g", "Green"),
       "yellow": ("y", "Yellow"), "red": ("r", "Red")}

def section(id_, title, inner, extra_cls=""):
    cl = f' class="{extra_cls}"' if extra_cls else ""
    return f'<section id="{id_}"{cl}><h2>{esc(title)}</h2>{inner}</section>'

def render(d, c):
    meta = d.get("meta", {})
    items = d.get("ms", {}).get("items", []) + d.get("extra_returns", [])
    subj = next(i for i in items if i.get("role") == "subject")
    peers = [i for i in items if i.get("role") == "peer"]
    css = re.search(r"<style>(.*?)</style>", TEMPLATE.read_text(), re.S).group(1)
    sv = c.get("val", {}).get("subject") or {}
    metrics = sv.get("metrics", {})
    show = ["P/B", "P/E (last FY)", "Fwd P/E (NTM)", "P/S"] + (["EV/EBITDA"] if meta.get("show_ev_ebitda", True) else [])
    att = c.get("attribution") or {}
    ex = d.get("execution") or {}
    fwd = metrics.get("Fwd P/E (NTM)", {})
    a_rel = (c.get("val", {}).get("relative") or {})

    # header
    chips = [
        f'<span class="chip neg">From 1Y high <b>{pct(c.get("from_1y_high"))}</b></span>',
        f'<span class="chip {cls_sign((subj.get("perf") or {}).get("YTD"))}">YTD <b>{pct((subj.get("perf") or {}).get("YTD"))}</b></span>',
    ]
    if att:
        chips.append(f'<span class="chip">vs {esc(att["benchmark"])} ({att["window"]}) <b>{pp(att["company"])}</b></span>')
    if fwd:
        chips.append(f'<span class="chip">Fwd P/E <b>{mult(fwd.get("now"))}</b> · {esc(fwd.get("label", ""))}</span>')
    cl = (d.get("attribution") or {}).get("classification")
    if cl:
        chips.append(f'<span class="chip class">{esc(cl)}</span>')
    if ex.get("verdict"):
        chips.append(f'<span class="chip class">Execution: {esc(ex["verdict"])}</span>')
    header = (f'<header class="top"><div class="eyebrow">Beaten-Down Check · {esc(meta.get("exchange", ""))}</div>'
              f'<h1>{esc(meta.get("company", subj.get("q")))} ({esc(meta.get("ticker", ""))})</h1>'
              f'<div class="meta">Price {subj.get("price")} {esc(subj.get("ccy", ""))} · {esc(subj.get("quote_time", ""))} · '
              f'Report date {report_date(meta).isoformat()}</div><div class="chips">{"".join(chips)}</div></header>')
    nav_items = [("bottom-line", "Bottom line"), ("valuation", "Valuation"), ("anatomy", "Drawdown"),
                 ("attribution", "Sector vs company"), ("execution", "Execution"), ("bear", "Bear view"),
                 ("priced-in", "Priced in"), ("open", "Open questions"), ("sources", "Sources")]
    nav = '<nav class="toc">' + "".join(f'<a href="#{a}">{b}</a>' for a, b in nav_items) + "</nav>"

    parts = [header, nav]
    bl = d.get("bottom_line") or []
    bl = [bl] if isinstance(bl, str) else bl
    parts.append(section("bottom-line", "Bottom line", "".join(f"<p>{md(p)}</p>" for p in bl), "bottom-line"))

    # valuation
    v = [f"<p>{md((d.get('valuation_notes') or {}).get('summary', ''))}</p>"]
    if metrics:
        by = int(meta.get("band_years", 5))
        v.append(f'<h3>Versus its own history <span class="src">({by}-year band, fiscal year-ends)</span></h3><div class="bands">')
        for n in show:
            m = metrics.get(n, {})
            if not ok(m.get("lo")):
                continue
            now_v = m.get("now") if ok(m.get("now")) and m["now"] > 0 else None
            s_lo = min(m["lo"], now_v) if now_v else m["lo"]
            s_hi = max(m["hi"], now_v) if now_v else m["hi"]
            span = (s_hi - s_lo) or 1
            pos = lambda x: max(0, min(100, (x - s_lo) / span * 100)) if ok(x) else None
            marks = (f'<i class="rng" style="left:{pos(m["lo"]):.1f}%;width:{pos(m["hi"]) - pos(m["lo"]):.1f}%"></i>'
                     f'<i class="med" style="left:{pos(m["med"]):.1f}%"></i>')
            if ok(m.get("last_ye")):
                marks += f'<i class="peak" style="left:{pos(m["last_ye"]):.1f}%"></i>'
            if ok(m.get("now")) and m["now"] > 0:
                marks += f'<i class="now" style="left:{pos(m["now"]):.1f}%"></i>'
            v.append(f'<div class="band-row"><div class="band-label">{esc(n)}<span>{mult(m.get("now"))} · {esc(m.get("label", ""))}</span></div>'
                     f'<div class="band">{marks}<span class="lo">{mult(s_lo)}</span><span class="hi">{mult(s_hi)}</span></div></div>')
        v.append('</div><div class="legend"><span><i style="background:var(--accent)"></i>Now</span>'
                 '<span><i style="background:var(--accent-soft);border-radius:2px;width:16px"></i>5y range</span>'
                 '<span><i style="border:2px solid var(--muted)"></i>Last year-end</span>'
                 '<span><i style="background:var(--muted);border-radius:0;width:2px"></i>Median</span></div>')
        rows = [[esc(n), mult(m.get("now")), mult(m.get("last_ye")), mult(m.get("lo")), mult(m.get("med")), mult(m.get("hi")),
                 esc(f'{m.get("label", "—")}; {pct(m.get("vs_med"))} vs median' + (f'; {pct(m.get("vs_last_ye"))} vs last YE' if ok(m.get("vs_last_ye")) else ""))]
                for n in show for m in [metrics.get(n, {})]]
        v.append(table(["Metric", "Now", f"Last YE (FY{sv.get('last_fy')})", "Low", "Median", "High", "Position"], rows, num_cols=(1, 2, 3, 4, 5)))
        v.append("<h3>Versus peers and sector</h3>")
        prow = []
        for n in show:
            r = a_rel.get(n, {})
            prow.append([esc(n), mult(metrics.get(n, {}).get("now")), mult(r.get("peer_median")), pct(r.get("prem_now")),
                         pct(r.get("prem_avg")) + (f' <span class="src">({r["n_years"]}y)</span>' if r.get("n_years") else "")])
        v.append(table(["Metric", esc(meta.get("ticker", "Subject")), "Peer median", "Prem/disc now", "Avg prem/disc"], prow, num_cols=(1, 2, 3, 4)))
        sa = c["val"].get("ms_sector_avg")
        if sa:
            v.append(f'<p class="src">MarketScreener sector table (largest companies in the industry, by size — not a business-model peer set): '
                     f'average P/E {mult(sa["PE"])}, EV/Sales {mult(sa["EV_SALES"])}, EV/EBITDA {mult(sa["EV_EBITDA"])} vs '
                     f'{esc(meta.get("ticker", ""))} {mult(metrics.get("P/E (last FY)", {}).get("now"))} trailing P/E. Members: {esc(", ".join(sa["members"]))}.</p>')
        notes = list((d.get("valuation_notes") or {}).get("notes", []))
        notes.append(f"Fwd P/E (NTM) blends current-FY and next-FY consensus EPS ({sv.get('ntm_weight_current_fy')} weight on FY{sv.get('current_fy')}); "
                     "its history uses each year-end price ÷ the following year's reported EPS (hindsight).")
        notes.append("Bands use fiscal year-end values, so the true intra-year range was wider. Peer history is aligned by fiscal-year label; "
                     "peers with different year-ends are approximate.")
        v.append("<div class='callout'>" + "<br>".join(md(n) for n in notes) + "</div>")
        v.append(f'<div class="src">Valuation: MarketScreener, fetched {esc(d.get("ms", {}).get("fetched", "")[:10])}. Peers: '
                 f'{esc(", ".join((p.get("name") or p["q"]) for p in peers))}.</div>')
    else:
        v.append(f"<p>{md((d.get('valuation_notes') or {}).get('fallback', 'Valuation history unavailable; current multiples only.'))}</p>")
    parts.append(section("valuation", "Valuation snapshot", "".join(v)))

    # drawdown anatomy
    rr, rc = [], []
    order = [subj] + [i for i in items if i.get("role") == "market"] + [i for i in items if i.get("role") == "sector"] + peers
    for i in order:
        perf = i.get("perf") or {}
        rr.append([esc(i.get("name") or i["q"]), esc(i.get("why") or i.get("role", "").title())] +
                  [f'<span class="{cls_sign(perf.get(w))}">{pct(perf.get(w))}</span>' for w in WINDOWS])
        rc.append("subject" if i is subj else "")
    if peers:
        rr.append(["Peer median", ""] + [pct(c["peer_median_perf"].get(w)) for w in WINDOWS])
        rc.append("")
    a = [table(["Name", "Why in basket"] + WINDOWS, rr, num_cols=tuple(range(2, 7)), row_classes=rc),
         f'<div class="src">Returns: MarketScreener performance tables, local currency, {esc(subj.get("quote_time", ""))}. '
         f'From 1Y high uses the intraday 1-year high ({(subj.get("range_1y") or [None, None])[1]}).</div>',
         "<h3>Step-down events</h3><ul class='timeline'>"]
    for s in sorted(d.get("step_downs", []), key=lambda s: str(s.get("date", ""))):
        a.append(f'<li><span class="date">{esc(s.get("date"))}</span><span class="move">{esc(s.get("move"))}</span>'
                 f'<span>{md(s.get("trigger"))}' + (f' <span class="src">Peers that day: {esc(s["peers"])}</span>' if s.get("peers") else "") + "</span></li>")
    a.append("</ul>")
    parts.append(section("anatomy", "Drawdown anatomy", "".join(a)))

    # attribution
    at = []
    if att:
        at.append(table(["Component", "Basis", f"Contribution ({att['window']})"], [
            ["Market", esc(next((i.get("name") or i["q"] for i in items if i.get("role") == "market"), "home index")), pct(att["market"])],
            ["Sector / peers", f"{esc(att['benchmark'])} − market", pp(att["sector"])],
            ["Company-specific", f"stock − {esc(att['benchmark'])}", pp(att["company"])],
            [f"<b>Total</b>", esc(meta.get("ticker", "")), f"<b>{pct(att['total'])}</b>"]], num_cols=(2,)))
        if ok(att.get("company_share")):
            at.append(f'<p class="src">Company-specific share of the move: {att["company_share"]:.0%} (rule of thumb suggests: {esc(att["suggested"])}).</p>')
    e = c.get("estimates")
    if e:
        est = d["estimates"]
        at.append("<h3>Estimate cuts vs. de-rating</h3>" + table(
            ["", f"Then ({esc(est['then'].get('date', ''))})", f"Now ({esc(est['now'].get('date', ''))})", "Change"],
            [[esc(est.get("metric", "Consensus EPS")), esc(est["then"]["estimate"]), esc(est["now"]["estimate"]), pct(e["d_est"])],
             ["Implied multiple", mult(e["mult_then"]), mult(e["mult_now"]), pct(e["d_mult"])],
             ["Price", esc(est["then"]["price"]), esc(est["now"]["price"]), pct(e["d_price"])]], num_cols=(1, 2, 3)))
        if e["d_est"] >= 0 and e["d_price"] < 0:
            split = "estimates rose, so the whole decline is de-rating"
        elif e["d_est"] < 0 and e["d_mult"] >= 0:
            split = "the multiple held or rose, so the whole decline is estimate cuts"
        else:
            split = f'about {e["est_share"]:.0%} estimate cuts, {e["mult_share"]:.0%} de-rating (log shares)'
        at.append(f'<p class="formula">(1 {pct(e["d_est"])}) × (1 {pct(e["d_mult"])}) − 1 = {pct(e["d_price"])} → {split}.</p>')
        if est.get("note"):
            at.append(f'<p class="src">{md(est["note"])}</p>')
    ad = d.get("attribution") or {}
    at.append(f"<h3>Classification: {esc(ad.get('classification', '—'))}</h3><p>{md(ad.get('rationale', ''))}</p>")
    parts.append(section("attribution", "Sector vs. company", "".join(at)))

    # execution
    x = []
    q = ex.get("quarters")
    if q:
        x.append('<h3>Quarterly trend <span class="src">(primary documents)</span></h3>' +
                 table(["Metric"] + [esc(l) for l in q["labels"]], [[esc(r["metric"])] + [esc(v) for v in r["values"]] for r in q["rows"]],
                       num_cols=tuple(range(1, len(q["labels"]) + 1))))
    if ok(c.get("ioma")) and ex.get("ioma"):
        io = ex["ioma"]
        x.append(f'<p class="formula">IOMA ({esc(io.get("period", "latest quarter"))}) = ΔAdj OI ÷ ΔRevenue YoY = '
                 f'({io["adj_oi_now"]:,} − {io["adj_oi_prior"]:,}) ÷ ({io["rev_now"]:,} − {io["rev_prior"]:,}) = <b>{c["ioma"]:.1%}</b></p>')
    if ok(c.get("ioma")) and (ex.get("ioma") or {}).get("note"):
        x.append(f'<p class="src">{md(ex["ioma"]["note"])}</p>')
    if ex.get("guidance"):
        kinds = {"cut": "r", "withdrawn": "r", "lowered": "r", "raised": "g", "maintained": "n", "initiated": "n", "mixed": "y"}
        def vs_prior(s):
            s = str(s or "")
            m = re.search(r"\b(cut|withdrawn|lowered|raised|maintained|initiated|mixed)\b", s, re.I)
            if not m:
                return md(s)
            rest = s.strip()
            if rest.lower().startswith(m.group(1).lower()):
                rest = rest[len(m.group(1)):].strip()
            return pill(kinds[m.group(1).lower()], m.group(1).title()) + (f' <span class="src">{md(rest)}</span>' if rest else "")
        x.append("<h3>Guidance history</h3>" + table(["Date", "Period", "Guide", "vs prior", "vs consensus"],
                 [[esc(g.get("date")), esc(g.get("period")), md(g.get("guide")), vs_prior(g.get("vs_prior")),
                   md(g.get("vs_consensus", ""))] for g in ex["guidance"]]))
    pq = ex.get("peer_quarter")
    if pq:
        x.append("<h3>Versus peers (latest quarter)</h3>" + table(["Company"] + [esc(h) for h in pq["columns"]],
                 [[esc(r["name"])] + [esc(v) for v in r["values"]] for r in pq["rows"]],
                 row_classes=["subject" if r.get("subject") else "" for r in pq["rows"]]))
    if ex.get("scorecard"):
        x.append("<h3>Scorecard</h3>" + table(["Dimension", "Signal", "Evidence"],
                 [[esc(s["dimension"]), pill(*SIG.get(str(s.get("signal", "")).lower(), ("n", s.get("signal", "")))), md(s.get("evidence"))]
                  for s in ex["scorecard"]]))
    if ex.get("verdict"):
        x.append(f'<div class="callout"><b>Execution verdict: {esc(ex["verdict"])}.</b> {md(ex.get("verdict_line", ""))}</div>')
    parts.append(section("execution", "Execution check", "".join(x)))

    # bear view
    b = d.get("bear") or {}
    bh = [f"<p>{md(b.get('summary', ''))}</p>"]
    for k, arg in enumerate(b.get("arguments", []), 1):
        bh.append(f'<div class="bear"><h3><span class="rank">#{k}</span>{esc(arg.get("title"))}</h3><p>{md(arg.get("argument"))}</p><dl>'
                  f'<dt>Evidence for</dt><dd>{md(arg.get("for"))}</dd><dt>Evidence against</dt><dd>{md(arg.get("against"))}</dd>'
                  f'<dt>Testable when</dt><dd>{md(arg.get("testable"))}</dd></dl></div>')
    if b.get("analyst_actions"):
        bh.append("<h3>Analyst actions during the drawdown</h3>" + table(["Date", "Firm", "Action", "Stated reason"],
                  [[esc(r.get("date")), esc(r.get("firm")), esc(r.get("action")), md(r.get("reason"))] for r in b["analyst_actions"]]))
    if b.get("positioning"):
        bh.append(f"<h3>Positioning</h3><p>{md(b['positioning'])}</p>")
    parts.append(section("bear", "Consensus bear view", "".join(bh)))

    # priced in
    pi = d.get("priced_in") or {}
    ph = []
    if pi.get("implied"):
        ph.append(f"<h3>Implied expectations</h3><p>{md(pi['implied'])}</p>")
    if pi.get("breakers"):
        ph.append("<h3>What would break the bear case</h3><ol>" + "".join(f"<li>{md(s)}</li>" for s in pi["breakers"]) + "</ol>")
    if pi.get("catalysts"):
        ph.append("<h3>Catalyst calendar</h3>" + table(["Date", "Event", "What to watch"],
                  [[esc(r.get("date")), esc(r.get("event")), md(r.get("watch"))] for r in pi["catalysts"]]))
    if pi.get("checklist"):
        def status(r):
            s = str(r.get("status", "")).lower()
            kind = ("r" if r.get("type", "").lower() == "trap" else "g") if s == "present" else "n"
            return pill(kind, s.title() or "—")
        ph.append("<h3>Value trap vs. overshoot</h3>" + table(["Signal", "Type", "Status", "Note"],
                  [[esc(r.get("signal")), esc(r.get("type")), status(r), md(r.get("note"))] for r in pi["checklist"]]))
    if pi.get("setup"):
        ph.append(f'<div class="setup"><b>The setup.</b> {md(pi["setup"])}</div>')
    parts.append(section("priced-in", "What's priced in", "".join(ph)))

    oq = d.get("open_questions") or []
    parts.append(section("open", "Open questions", "<ul>" + "".join(f"<li>{md(s)}</li>" for s in oq) + "</ul>"))
    src = d.get("sources") or {}
    sh = []
    for k in ("primary", "secondary"):
        if src.get(k):
            sh.append(f"<h3>{k.title()}</h3><ol class='sources'>" + "".join(
                f'<li>{md(s.get("text"))}' + (f' — <a href="{html.escape(s["url"])}">{esc(s["url"])}</a>' if s.get("url") else "") + "</li>"
                for s in src[k]) + "</ol>")
    parts.append(section("sources", "Sources", "".join(sh)))

    title = f"BDC · {meta.get('ticker', subj.get('q'))}"
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{esc(title)}</title><style>{css}</style></head><body><div class='wrap'>{''.join(parts)}</div></body></html>")

# ---------------------------------------------------------------- checks
def check(d):
    problems = []
    blob = json.dumps(d)
    for m in re.findall(r'"<[^"<>]{2,60}>"', blob):
        problems.append(f"placeholder left: {m}")
    for key in ("meta", "ms", "bottom_line", "attribution", "execution", "bear", "priced_in", "sources"):
        if not d.get(key):
            problems.append(f"missing section: {key}")
    need = [("valuation_notes", "summary"), ("attribution", "classification"), ("attribution", "rationale"),
            ("execution", "scorecard"), ("execution", "verdict"), ("bear", "summary"), ("bear", "arguments"),
            ("priced_in", "checklist"), ("priced_in", "setup")]
    for a, b in need:
        if not (d.get(a) or {}).get(b):
            problems.append(f"missing {a}.{b} (main-session synthesis)")
    return problems

SKELETON = {
    "meta": {"company": "<company name>", "ticker": "<ticker>", "exchange": "<exchange>", "report_date": "<YYYY-MM-DD>",
             "band_years": 5, "show_ev_ebitda": True},
    "ms": "<paste the msExtract() result here unchanged>",
    "extra_returns": [],
    "valuation_notes": {"summary": "<1–2 sentences: where it sits in its band and vs peers; which metric the market prices it on>",
                        "notes": ["<basis caveats, e.g. reported vs adjusted EPS>"]},
    "step_downs": [{"date": "<YYYY-MM-DD>", "move": "<−x.x%>", "trigger": "<what happened>", "peers": "<peer moves that day>"}],
    "attribution": {"window": "1Y", "benchmark": "peer_median", "classification": "<Sector-driven | Mixed | Company-specific>",
                    "rationale": "<arithmetic + timing + any style/factor driver>"},
    "estimates": {"metric": "<e.g. FY27 consensus EPS>", "then": {"date": "<date>", "price": 0, "estimate": 0},
                  "now": {"date": "<date>", "price": 0, "estimate": 0}, "note": "<source/caveat>"},
    "execution": {"quarters": {"labels": ["<Q>", "<Q>", "<Q>", "<Q>"], "rows": [{"metric": "Revenue YoY", "values": ["<x%>", "", "", ""]}]},
                  "ioma": {"period": "<Q vs Q-1Y>", "adj_oi_now": 0, "adj_oi_prior": 0, "rev_now": 0, "rev_prior": 0},
                  "guidance": [{"date": "<date>", "period": "<FY26>", "guide": "<guide>", "vs_prior": "<Cut|Raised|Maintained|Withdrawn|Initiated>", "vs_consensus": "<below/in line/above>"}],
                  "peer_quarter": {"columns": ["Rev YoY", "GM", "OM", "Guide direction"], "rows": [{"name": "<ticker>", "subject": True, "values": ["", "", "", ""]}]},
                  "scorecard": [{"dimension": d, "signal": "<g|y|r>", "evidence": "<evidence>"} for d in
                                ["Growth", "Margins", "Guidance credibility", "Balance sheet", "Competitive position"]],
                  "verdict": "<broken | slipping | intact>", "verdict_line": "<one line>"},
    "bear": {"summary": "<consensus bear thesis in the market's terms>",
             "arguments": [{"title": "<title>", "argument": "<full-strength argument>", "for": "<evidence>", "against": "<evidence>", "testable": "<when>"}],
             "analyst_actions": [{"date": "<date>", "firm": "<firm>", "action": "<action>", "reason": "<stated reason>"}],
             "positioning": "<short interest / local equivalent, level, trend, as-of, source>"},
    "priced_in": {"implied": "<what the price implies, arithmetic shown>", "breakers": ["<observable signpost>"],
                  "catalysts": [{"date": "<date>", "event": "<event>", "watch": "<what to watch>"}],
                  "checklist": [{"signal": s, "type": t, "status": "<present|absent|unclear>", "note": "<note>"} for s, t in [
                      ("Estimates still being cut", "Trap"), ("Structural, not cyclical problem", "Trap"), ("Guidance credibility broken", "Trap"),
                      ("Balance sheet needs capital", "Trap"), ("Share loss to named peers", "Trap"), ("Management churn", "Trap"),
                      ("Estimates stable while price fell", "Overshoot"), ("Multiple at/below historical trough", "Overshoot"),
                      ("Sector selloff dragging a stronger operator", "Overshoot"), ("Capitulation signs", "Overshoot"),
                      ("Insider buying / buybacks", "Overshoot"), ("Bad news no longer moves the stock", "Overshoot")]],
                  "setup": "<3–4 sentences: trap / overshoot / too early, and what would settle it>"},
    "bottom_line": ["<5–7 sentences: valuation position, classification, execution verdict, bear thesis, what's priced in, the setup>"],
    "open_questions": ["<what couldn't be verified / next step>"],
    "sources": {"primary": [{"text": "<company, document, date>", "url": "<url>"}], "secondary": [{"text": "<outlet, title, date>", "url": "<url>"}]},
}

def main(argv):
    if not argv or argv[0] not in ("skeleton", "calc", "build"):
        print(__doc__)
        return 2
    if argv[0] == "skeleton":
        print(json.dumps(SKELETON, indent=1, ensure_ascii=False))
        return 0
    out = None
    if "-o" in argv:
        k = argv.index("-o")
        out = argv[k + 1]
        argv = argv[:k] + argv[k + 2:]
    d = load(argv[1:])
    c = compute(d)
    print_calc(d, c)
    if argv[0] == "build":
        probs = check(d)
        for p in probs:
            print("CHECK", p)
        Path(out or f"BDC_{d.get('meta', {}).get('ticker', 'X')}_{report_date(d.get('meta', {})).isoformat()}.html").write_text(render(d, c))
        print("wrote", out)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
