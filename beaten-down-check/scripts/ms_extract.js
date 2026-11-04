// MarketScreener extractor for BDC Step 1 (+ returns for Step 2).
// Run with the built-in browser's javascript_tool on any marketscreener.com page:
// paste this whole file, then on the last line call it, e.g.
//   await msExtract([{q:"Boston Scientific", role:"subject"}, {q:"Medtronic", role:"peer"},
//                    {q:"S&P 500", role:"market"}, {q:"iShares Medical Devices", role:"sector"}])
// Each item: q = search text (company name works best), role = subject | peer | market | sector,
// optional name (display name), why (one line: why it's in the basket), and
// path = "/quote/stock/SLUG-123/" to skip the search when the first hit is wrong.
// ETF pages on MarketScreener usually lack the returns table — put sector ETFs in extra_returns instead.
// Returns compact JSON you can save straight into the BDC data file as "ms".
async function msExtract(items) {
  const P = new DOMParser();
  const get = async (u) => P.parseFromString(await (await fetch(u, { credentials: "include" })).text(), "text/html");
  const txt = (el) => (el ? el.textContent.replace(/\s+/g, " ").trim() : "");
  const num = (s) => { const v = parseFloat(String(s || "").replace(/,/g, "").replace(/[x%$]/g, "").trim()); return isNaN(v) ? null : v; };
  const rows = (t) => [...t.rows].map((r) => [...r.cells].map(txt));

  function findPath(doc, q) {
    const words = q.toUpperCase().split(/\s+/).filter((w) => w.length > 1);
    let fallback = null;
    for (const a of doc.querySelectorAll('a[href*="/quote/"]')) {
      const h = (a.getAttribute("href").match(/\/quote\/(stock|index|etf|fund)\/[^/]+\//) || [])[0];
      if (!h) continue;
      const t = txt(a).toUpperCase();
      if (words.length && t.includes(words[0])) return h;
      if (!fallback && /\/(index|etf)\//.test(h) && t) fallback = h;
    }
    return fallback;
  }

  function parseValuation(doc) {
    const T = [...doc.querySelectorAll("table")];
    const vt = T.find((t) => t.rows.length > 10 && /Fiscal Period/.test(txt(t.rows[0])));
    if (!vt) return null;
    const head = rows(vt)[0];
    const years = head.slice(1).map((y) => parseInt(y, 10));
    const want = { "P/E": "PE", "PBR": "PBR", "Capitalization / Revenue": "PS", "EV / Revenue": "EV_SALES",
      "EV / EBITDA": "EV_EBITDA", "EPS": "EPS", "Reference price": "REF_PRICE" };
    const v = { fy_end: (head[0].match(/Fiscal Period:\s*(\w+)/) || [])[1] || null, years };
    for (const r of rows(vt).slice(1)) {
      const k = want[(r[0] || "").replace(/\s*\d$/, "").trim()];
      if (k) v[k] = years.map((_, i) => num(r[i + 1]));
    }
    const pt = T.find((t) => /P\/E \(Y\)/.test(txt(t)));
    if (pt) {
      const sec = rows(pt).slice(1).filter((c) => c.length >= 5).map((c) => { const o = c[0] ? 0 : 1; return [c[o], num(c[o + 1]), num(c[o + 2]), num(c[o + 3])]; });
      v.sector_table = { cols: ["name", "PE", "EV_SALES", "EV_EBITDA"], rows: sec };
    }
    return v;
  }

  function parseQuotes(doc) {
    const T = [...doc.querySelectorAll("table")];
    const q = {};
    const top = T[0] ? rows(T[0]) : [];
    if (top[1]) { q.price = num(top[1][0].split(" ")[0]); q.ccy = (top[1][0].split(" ")[1] || "").trim(); }
    if (top[0]) q.quote_time = top[0][0];
    const map = { "1 week": "1W", "1 month": "1M", "3 months": "3M", "6 months": "6M", "current year": "YTD", "1 year": "1Y", "3 years": "3Y", "5 years": "5Y" };
    q.perf = {};
    for (const t of T) {
      for (const raw of rows(t)) {
        const r = raw.filter((c) => c !== ""); // raw HTML has blank spacer cells
        const k = map[(r[0] || "").toLowerCase()];
        if (!k) continue;
        if (r.length === 2 && /%/.test(r[1])) q.perf[k] = Math.round(num(r[1]) * 100) / 10000;
        if (r.length >= 3 && k === "1Y") q.range_1y = [num(r[1]), num(r[2])];
      }
    }
    return q;
  }

  const out = [];
  for (const it of items) {
    try {
      let path = it.path;
      if (!path) path = findPath(await get("/search/?q=" + encodeURIComponent(it.q)), it.q);
      if (!path) { out.push({ q: it.q, role: it.role, error: "no MarketScreener match — pass path" }); continue; }
      const rec = { ...it, path, ...parseQuotes(await get(path + "quotes/")) }; // carries name/why through
      if (/\/stock\//.test(path)) rec.val = parseValuation(await get(path + "valuation/"));
      if (rec.val && it.role !== "subject") delete rec.val.sector_table;
      out.push(rec);
    } catch (e) {
      out.push({ q: it.q, role: it.role, error: String(e) });
    }
  }
  return { source: "MarketScreener", fetched: new Date().toISOString(), items: out };
}
