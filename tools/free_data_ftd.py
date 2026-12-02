#!/usr/bin/env python
r"""FREE-DATA FOLLOW-THROUGH-DAY (FTD) STUDY - research only, paper only, never places orders.

WHAT IT DOES (one run, free sources only, no paid feeds, no sign-up needed for the core study)
  1. Writes RULES_FTD_DREW.md FIRST, before any data is downloaded (pre-registration).
  2. Downloads daily open/high/low/close/volume from Yahoo's public chart endpoint: S&P 500 (^GSPC), SPY, Nasdaq Composite (^IXIC), QQQ,
     plus VIX, 10-year and 3-month yields, the dollar index and oil for context, with an honest
     client name in every request (never a fake browser header). Dates are
     converted to the exchange's own time zone (America/New_York), so a bar carries the same
     date TradingView shows (no UTC one-day shift). Every series is guarded: enough rows,
     genuinely daily spacing, real volume.
  3. Optional free extras (skipped cleanly if missing):
       - FRED macro series (CPI, fed funds, 2y/10y yields, curve, credit spread) if the user env
         var FRED_API_KEY is set (free key: fred.stlouisfed.org). Without it, CPI comes from the
         BLS public API (no key) and yields/oil/dollar/VIX come from Yahoo.
       - Headlines around each dip's top and bottom from the New York Times Article Search API
         if the user env var NYT_API_KEY is set (free key: developer.nytimes.com). Cached, rate
         limited to 5 calls a minute.
  4. Finds every dip and every follow-through day under Drew's rules, for each variant:
       index (S&P 500, SPY, Nasdaq) x dip size (5%, 8%) x low (close, intraday), plus
       "both the S&P 500 and the Nasdaq must give an FTD in the same rally".
  5. For every FTD: returns after 1 week, 1 month, 6 weeks, 3, 6, 12 months; failed within 25
     days?; Drew's trade (buy at the FTD close, sell after 30 trading days or on a close below
     the rally low); a 3-month hold with no stop; the same trade on random up days in the same
     dip (placebo); buying 5 days after the low; results by era.
  6. Context for every dip: peak, low, % drop, days down, days to recover, macro at the top and
     the bottom, top headlines, and a rough cause tag from headline keywords.
  7. Prints the bar-by-bar table for 2026-10-28 onward (SPY, S&P 500, Nasdaq, QQQ) so it can be
     checked against TradingView, then writes REPORT_FTD_FREE.md and CSVs.

RUN
    E:\miniconda\python.exe free_data_ftd.py                (everything available)
    E:\miniconda\python.exe free_data_ftd.py --no-news      (skip headlines)
    E:\miniconda\python.exe free_data_ftd.py --no-macro     (skip macro)
Output goes to .\ftd_free_data\ next to this script.

Keys are read ONLY from user environment variables. They are never printed or written to disk.
"""
import os, sys, json, time, zlib, argparse, datetime as dt
from urllib.parse import quote

import numpy as np
import pandas as pd
import requests

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- the rules (fixed before data)
RULES = {
    "lookback_high": 63,          # dip = close at least X% below the highest close of 63 sessions
    "dip_sizes": [0.05, 0.08],
    "ftd_gain": 0.0125,           # FTD close up >= 1.25% vs the previous close
    "ftd_days": (4, 7),           # on rally day 4 to 7 (day 1 = first up close after the low)
    "volume_rule": "volume higher than the previous session, same series",
    "low_modes": ["close", "intraday"],
    "hold_days": 30,              # Drew's trade: about 6 weeks
    "fail_window": 25,            # 'failed' = a close below the rally low within 25 sessions
    "cost_per_side": 0.0002,      # same trade cost the project's engine uses
    "placebo_reps": 5000,
    "verdict": ("A variant is a keeper only if (a) its average trade beats random up days in "
                "the same dips at a rank >= 95% over the full history AND (b) its average trade "
                "is positive after costs in 2010-2026. With several variants tried, the strict "
                "bar is 1 - 0.05 / (number of variants). A keeper goes to the paper test only."),
    "eras": [(1970, 1999), (2000, 2009), (2010, 2019), (2020, 2100)],
}
INDEXES = {"S&P 500": "^GSPC", "SPY": "SPY", "Nasdaq": "^IXIC", "QQQ": "QQQ"}
SIGNAL_INDEXES = ["S&P 500", "SPY", "Nasdaq"]          # QQQ is printed in the bar table only
CONTEXT = {"VIX": "^VIX", "10y yield": "^TNX", "3m yield": "^IRX",
           "Dollar index": "DX-Y.NYB", "Oil (WTI)": "CL=F"}
FRED_SERIES = {"CPI": "CPIAUCSL", "Fed funds": "DFF", "2y yield": "DGS2", "10y yield (FRED)": "DGS10",
               "10y-2y curve": "T10Y2Y", "High-yield spread": "BAMLH0A0HYM2"}
CAUSES = {
    "inflation / rates": ["inflation", "consumer price", "cpi", "prices rise", "wage", "bond yield",
                          "treasury yield", "interest rate", "rates rise", "yields"],
    "Fed": ["federal reserve", "the fed", "fed ", "powell", "volcker", "greenspan", "bernanke",
            "yellen", "rate increase", "rate hike", "tightening", "rate cut"],
    "war / geopolitics": ["war", "invasion", "invade", "missile", "terror", "attack", "military",
                          "iraq", "iran", "israel", "ukraine", "russia", "middle east", "gulf",
                          "north korea", "taiwan"],
    "trade / politics / tweets": ["tariff", "trade war", "trade talks", "sanction", "election",
                                  "shutdown", "debt ceiling", "impeach", "tweet", "trump",
                                  "congress", "white house", "budget"],
    "earnings / tech / valuations": ["earnings", "profit", "technology", "tech stocks", "chip",
                                     "semiconductor", "internet", "dot-com", "bubble", "valuation",
                                     "artificial intelligence", " a.i.", "nvidia", "apple",
                                     "microsoft", "amazon"],
    "credit / banks": ["bank", "credit", "default", "lehman", "mortgage", "subprime", "bailout",
                       "liquidity", "hedge fund", "debt crisis", "insolvency", "savings and loan"],
    "pandemic / health": ["virus", "covid", "coronavirus", "pandemic", "outbreak", "ebola", "sars"],
    "oil / energy": ["oil", "opec", "crude", "gasoline", "energy prices"],
}
NOV_TABLE_FROM = "2026-10-28"

# Yahoo: research downloads use an honest client name (project rule: never fake browser
# headers). If Yahoo refuses it, the run stops and reports the refusal instead of working around it.
UA = {"User-Agent": "trading-research/1.0 (personal research script)"}



def md_table(df, index=False):
    """Markdown table without extra packages (pandas.to_markdown needs 'tabulate')."""
    if df is None or not len(df):
        return "(none)\n"
    d = df.reset_index() if index else df
    cols = [str(c) for c in d.columns]
    def fmt(x):
        if isinstance(x, float):
            return "" if np.isnan(x) else ("%.2f" % x).rstrip("0").rstrip(".")
        return str(x).replace("|", "/")
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in d.iterrows():
        lines.append("| " + " | ".join(fmt(v) for v in r.tolist()) + " |")
    return "\n".join(lines)


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- downloads
def yahoo_daily(sym):
    """Daily OHLCV + adjusted close. Dates in the exchange's own time zone."""
    last = None
    for host in ("query1", "query2"):
        url = ("https://%s.finance.yahoo.com/v8/finance/chart/%s"
               "?period1=0&period2=9999999999&interval=1d&events=div%%2Csplit"
               % (host, quote(sym, safe="")))
        try:
            r = requests.get(url, headers=UA, timeout=60)
        except Exception as e:
            last = str(e)[:80]
            continue
        if r.status_code != 200:
            last = "HTTP %d" % r.status_code
            continue
        try:
            res = r.json()["chart"]["result"][0]
            tz = res.get("meta", {}).get("exchangeTimezoneName") or "America/New_York"
            ts = pd.to_datetime(res["timestamp"], unit="s", utc=True).tz_convert(tz)
            idx = pd.DatetimeIndex([pd.Timestamp(t.date()) for t in ts])
            q = res["indicators"]["quote"][0]
            df = pd.DataFrame({k: q.get(k) for k in ("open", "high", "low", "close", "volume")},
                              index=idx)
            adj = (res["indicators"].get("adjclose") or [{}])[0].get("adjclose")
            df["adjclose"] = adj if adj is not None else df["close"]
            df = df.dropna(subset=["close"])
            df = df[~df.index.duplicated(keep="last")].sort_index()
            return df, None
        except Exception as e:
            last = "parse error: %s" % str(e)[:80]
    return None, last


def guard_daily(df, name, need=400):
    bad = []
    if df is None or not len(df):
        return ["%s: no data" % name]
    if len(df) < need:
        bad.append("%s: only %d rows" % (name, len(df)))
    gaps = pd.Series(df.index).diff().dt.days.dropna()
    if len(gaps) and gaps.median() > 5:
        bad.append("%s: median gap %.1f days - not daily data" % (name, gaps.median()))
    if len(df) >= 200 and (df.index[-1] - df.index[-200]).days > 400:
        bad.append("%s: last 200 rows span %d days - wrong bar size"
                   % (name, (df.index[-1] - df.index[-200]).days))
    return bad


def volume_start(df):
    """First date from which real daily volume exists (fewer than 5% zero/blank days a year,
    in every later year). The latest 5 rows are ignored (today's bar can be partial)."""
    v = df["volume"].iloc[:-5] if len(df) > 10 else df["volume"]
    zero = (v.fillna(0) <= 0).groupby(v.index.year).mean()
    bad_years = zero[zero >= 0.05].index
    if len(bad_years) == 0:
        return df.index[0]
    start_year = int(bad_years.max()) + 1
    later = df.index[df.index.year >= start_year]
    return later[0] if len(later) else None


def fred_series(sid, key):
    url = ("https://api.stlouisfed.org/fred/series/observations?series_id=%s&api_key=%s"
           "&file_type=json" % (sid, key))
    r = requests.get(url, timeout=60)
    if r.status_code != 200:
        return None
    obs = r.json().get("observations", [])
    s = pd.Series({pd.Timestamp(o["date"]): (float(o["value"]) if o["value"] not in (".", "") else np.nan)
                   for o in obs}).dropna().sort_index()
    return s


def bls_cpi(cache_path, first_year=1970):
    """CPI-U (CUUR0000SA0) from the BLS public API v1: no key, 10 years per call."""
    cache = {}
    if os.path.exists(cache_path):
        try:
            cache = json.load(open(cache_path))
        except Exception:
            cache = {}
    this_year = dt.date.today().year
    for y0 in range(first_year, this_year + 1, 10):
        y1 = min(y0 + 9, this_year)
        k = "%d-%d" % (y0, y1)
        if k in cache and y1 < this_year:
            continue
        try:
            r = requests.post("https://api.bls.gov/publicAPI/v1/timeseries/data/",
                              json={"seriesid": ["CUUR0000SA0"], "startyear": str(y0),
                                    "endyear": str(y1)}, timeout=60)
            data = r.json()["Results"]["series"][0]["data"]
            cache[k] = [[d["year"], d["period"], d["value"]] for d in data]
            time.sleep(1)
        except Exception as e:
            log("  BLS CPI %s failed: %s" % (k, str(e)[:60]))
    json.dump(cache, open(cache_path, "w"))
    rows = {}
    for vals in cache.values():
        for y, p, v in vals:
            if p.startswith("M") and p != "M13":
                try:                      # BLS marks missing months with "-" (e.g. Oct 2025)
                    rows[pd.Timestamp(int(y), int(p[1:]), 1)] = float(v)
                except (TypeError, ValueError):
                    continue
    return pd.Series(rows).sort_index() if rows else None


def nyt_headlines(begin, end, key, cache, q="stock market"):
    """Top 10 most relevant NYT articles in [begin, end]. Cached. 12 s between live calls."""
    ck = "%s_%s_%s" % (begin.strftime("%Y%m%d"), end.strftime("%Y%m%d"), q)
    if ck in cache:
        return cache[ck]
    params = {"q": q, "begin_date": begin.strftime("%Y%m%d"), "end_date": end.strftime("%Y%m%d"),
              "sort": "relevance", "api-key": key}
    docs = None
    for attempt in range(3):
        try:
            r = requests.get("https://api.nytimes.com/svc/search/v2/articlesearch.json",
                             params=params, timeout=60)
        except Exception:
            time.sleep(15)
            continue
        if r.status_code == 429:
            time.sleep(65)
            continue
        if r.status_code != 200:
            break
        j = r.json().get("response") or {}
        raw = j.get("docs") or []
        docs = [{"date": (d.get("pub_date") or "")[:10],
                 "headline": ((d.get("headline") or {}).get("main") or "").strip(),
                 "abstract": (d.get("abstract") or "").strip(),
                 "section": d.get("section_name") or "",
                 "url": d.get("web_url") or ""} for d in raw[:10]]
        break
    time.sleep(12)
    cache[ck] = docs if docs is not None else []
    return cache[ck]


def tag_cause(texts):
    t = " ".join(texts).lower()
    scores = {c: sum(t.count(w) for w in words) for c, words in CAUSES.items()}
    best = max(scores.values()) if scores else 0
    if best == 0:
        return "unknown (no headlines)" if not texts else "other", scores
    top = [c for c, s in scores.items() if s == best]
    return (top[0] if len(top) == 1 else "mixed: " + " + ".join(top)), scores


# ---------------------------------------------------------------- the FTD state machine
def find_ftds(df, dip, low_mode="close", rules=RULES):
    """Walk the series once. Returns (episodes, ftds, daylog).
    States: NONE -> CORR (in a dip, no rally) -> RALLY (counting days) -> CONF (after an FTD).
    A close below the rally low (or an intraday low below it, in 'intraday' mode) restarts the
    count. After an FTD fails, a new dip is measured from the rolling 63-day high (peak reset)."""
    c = df["close"].to_numpy(float)
    lo = df["low"].to_numpy(float)
    v = df["volume"].to_numpy(float)
    d = df.index
    n = len(df)
    L = rules["lookback_high"]
    hi = df["close"].rolling(L, min_periods=L).max().to_numpy(float)
    d_lo, d_hi = rules["ftd_days"]
    state, ep, day = "NONE", None, 0
    episodes, ftds, daylog = [], [], []

    def new_episode(i):
        w0 = max(0, i - L + 1)
        k = w0 + int(np.argmax(c[w0:i + 1]))
        return {"peak_date": d[k], "peak": c[k], "start_date": d[i], "low_date": d[i],
                "low": c[i], "low_px": lo[i] if np.isfinite(lo[i]) else c[i], "low_i": i,
                "ftd_date": None, "end_date": None, "end_reason": None}

    def violated(i, e):
        if low_mode == "intraday":
            return np.isfinite(lo[i]) and lo[i] < e["low_px"]
        return c[i] < e["low"]

    def update_low(i, e):
        if c[i] < e["low"]:
            e["low"], e["low_date"], e["low_i"] = c[i], d[i], i
        if np.isfinite(lo[i]) and lo[i] < e["low_px"]:
            e["low_px"] = lo[i]

    for i in range(n):
        if i == 0 or not np.isfinite(c[i]):
            daylog.append((d[i], state, 0))
            continue
        if state == "NONE":
            if np.isfinite(hi[i]) and c[i] <= hi[i] * (1 - dip):
                ep, state, day = new_episode(i), "CORR", 0
        elif state == "CORR":
            if violated(i, ep) or c[i] < ep["low"]:
                update_low(i, ep)
            elif c[i] >= ep["peak"]:
                ep["end_date"], ep["end_reason"] = d[i], "recovered without an FTD"
                episodes.append(ep); ep, state = None, "NONE"
            elif c[i] > c[i - 1]:
                state, day = "RALLY", 1
        elif state == "RALLY":
            day += 1
            pct = c[i] / c[i - 1] - 1
            vol_up = np.isfinite(v[i]) and np.isfinite(v[i - 1]) and v[i - 1] > 0 and v[i] > v[i - 1]
            if violated(i, ep):
                update_low(i, ep)
                state, day = "CORR", 0
            elif d_lo <= day <= d_hi and pct >= rules["ftd_gain"] and vol_up:
                ep["ftd_date"] = d[i]
                ftds.append({"date": d[i], "i": i, "day": day, "gain": pct,
                             "vol_ratio": v[i] / v[i - 1], "close": c[i],
                             "rally_low": ep["low"] if low_mode == "close" else ep["low_px"],
                             "low_close": ep["low"], "low_date": ep["low_date"],
                             "low_i": ep["low_i"], "peak": ep["peak"],
                             "peak_date": ep["peak_date"]})
                state = "CONF"
            elif c[i] >= ep["peak"]:
                ep["end_date"], ep["end_reason"] = d[i], "recovered without an FTD"
                episodes.append(ep); ep, state, day = None, "NONE", 0
        elif state == "CONF":
            if violated(i, ep):
                ep["end_date"], ep["end_reason"] = d[i], "FTD failed (closed below the rally low)"
                episodes.append(ep)
                ep, state, day = None, "NONE", 0
                if np.isfinite(hi[i]) and c[i] <= hi[i] * (1 - dip):
                    ep, state = new_episode(i), "CORR"
            elif c[i] >= ep["peak"] or (np.isfinite(hi[i]) and c[i] >= hi[i]):
                ep["end_date"], ep["end_reason"] = d[i], "FTD held (back to a 63-day high)"
                episodes.append(ep); ep, state, day = None, "NONE", 0
        daylog.append((d[i], state, day if state == "RALLY" else 0))
    if ep is not None:
        ep["end_reason"] = "still open"
        episodes.append(ep)
    return episodes, ftds, daylog


def trade(df, i, stop_level, rules=RULES):
    """Buy at close i; sell at the first close below stop_level, else after hold_days.
    Returns (return after costs, sessions held, stopped?) or None if not enough data."""
    c = df["close"].to_numpy(float)
    p = df["adjclose"].to_numpy(float)
    h, n = rules["hold_days"], len(df)
    if i + h >= n:
        return None
    j = i + h
    stopped = False
    for k in range(i + 1, i + h + 1):
        if c[k] < stop_level:
            j, stopped = k, True
            break
    return p[j] / p[i] - 1 - 2 * rules["cost_per_side"], j - i, stopped


def fwd(df, i, h):
    p = df["adjclose"].to_numpy(float)
    return p[i + h] / p[i] - 1 if i + h < len(p) else np.nan


def era_of(date):
    for a, b in RULES["eras"]:
        if a <= date.year <= b:
            return "%d-%s" % (a, "now" if b > 2090 else b)
    return "before %d" % RULES["eras"][0][0]


def analyse(df, ftds, rng_seed):
    """Per-FTD outcomes, placebo, baseline. Returns (rows, summary dict)."""
    c = df["close"].to_numpy(float)
    rows, placebo_pools = [], []
    for f in ftds:
        i = f["i"]
        t = trade(df, i, f["rally_low"])
        fail25 = any(c[k] < f["rally_low"] for k in range(i + 1, min(i + 1 + RULES["fail_window"], len(c))))
        b = trade(df, f["low_i"] + 5, f["rally_low"]) if f["low_i"] + 5 < len(c) else None
        pool = [k for k in range(f["low_i"] + 1, min(i + 11, len(c)))
                if k != i and c[k] > c[k - 1] and c[k] > f["rally_low"] and trade(df, k, f["rally_low"])]
        placebo_pools.append(pool if t else [])
        rows.append({
            "ftd_date": f["date"].date(), "era": era_of(f["date"]), "rally_day": f["day"],
            "gain_%": round(100 * f["gain"], 2), "volume_vs_prev": round(f["vol_ratio"], 2),
            "close": round(f["close"], 2), "rally_low": round(f["rally_low"], 2),
            "low_date": f["low_date"].date(), "peak_date": f["peak_date"].date(),
            "dip_%": round(100 * (f["low_close"] / f["peak"] - 1), 1),
            "ret_1w_%": round(100 * fwd(df, i, 5), 2), "ret_1m_%": round(100 * fwd(df, i, 21), 2),
            "ret_6w_%": round(100 * fwd(df, i, 30), 2), "ret_3m_%": round(100 * fwd(df, i, 63), 2),
            "ret_6m_%": round(100 * fwd(df, i, 126), 2), "ret_12m_%": round(100 * fwd(df, i, 252), 2),
            "failed_within_25d": bool(fail25),
            "trade_%": round(100 * t[0], 2) if t else np.nan,
            "trade_days": t[1] if t else np.nan, "stopped": t[2] if t else np.nan,
            "buy_5d_after_low_%": round(100 * b[0], 2) if b else np.nan,
        })
    R = pd.DataFrame(rows)
    summ = {"n": len(R)}
    done = R.dropna(subset=["trade_%"]) if len(R) else R
    if len(done):
        tr = done["trade_%"].to_numpy(float) / 100
        summ.update({
            "n_trades": len(done), "win_rate_%": round(100 * (tr > 0).mean(), 1),
            "avg_trade_%": round(100 * tr.mean(), 2), "median_trade_%": round(100 * np.median(tr), 2),
            "avg_win_%": round(100 * tr[tr > 0].mean(), 2) if (tr > 0).any() else np.nan,
            "avg_loss_%": round(100 * tr[tr <= 0].mean(), 2) if (tr <= 0).any() else np.nan,
            "stopped_%": round(100 * done["stopped"].astype(float).mean(), 1),
            "failed_25d_%": round(100 * R["failed_within_25d"].mean(), 1),
            "higher_3m_%": round(100 * (R["ret_3m_%"].dropna() > 0).mean(), 1) if R["ret_3m_%"].notna().any() else np.nan,
            "5000_to": round(5000 * float(np.prod(1 + tr)), 0),
            "avg_3m_hold_%": round(R["ret_3m_%"].dropna().mean(), 2),
            "avg_buy_5d_after_low_%": round(R["buy_5d_after_low_%"].dropna().mean(), 2),
            "avg_trade_2010+_%": round(done[pd.to_datetime(done["ftd_date"]).dt.year >= 2010]["trade_%"].mean(), 2)
            if (pd.to_datetime(done["ftd_date"]).dt.year >= 2010).any() else np.nan,
            "n_2010+": int((pd.to_datetime(done["ftd_date"]).dt.year >= 2010).sum()),
        })
        # placebo: one random up day from the same dip for every FTD, many times over
        pools = [p for p, ok in zip(placebo_pools, R["trade_%"].notna()) if ok]
        usable = [p for p in pools if p]
        if usable and len(usable) == len(pools):
            rng = np.random.default_rng(rng_seed)
            cache = {}

            def tr_of(k, stop):
                if (k, stop) not in cache:
                    cache[(k, stop)] = trade(df, k, stop)[0]
                return cache[(k, stop)]
            stops = [f["rally_low"] for f, ok in zip(ftds, R["trade_%"].notna()) if ok]
            means = np.empty(RULES["placebo_reps"])
            for r_ in range(RULES["placebo_reps"]):
                means[r_] = np.mean([tr_of(int(rng.choice(p)), s) for p, s in zip(pools, stops)])
            summ["placebo_avg_%"] = round(100 * means.mean(), 2)
            summ["rank_vs_random_%"] = round(100 * (means < tr.mean()).mean(), 1)
        else:
            summ["rank_vs_random_%"] = np.nan
            summ["placebo_note"] = "some FTDs had no other up day in the same dip"
    return R, summ


# ---------------------------------------------------------------- main
def write_rules(out):
    p = os.path.join(out, "RULES_FTD_DREW.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("# RULES_FTD_DREW - written by free_data_ftd.py BEFORE any data is downloaded\n\n")
        f.write("Written: %s\n\n" % dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
        f.write("- Dip: a close at least 5% (variant) or 8% (variant) below the highest close of the "
                "last 63 sessions.\n")
        f.write("- Day 1: the first up close after the lowest close of the dip.\n")
        f.write("- The low must hold: a close below the low (variant: an intraday low below the "
                "intraday low) restarts the count.\n")
        f.write("- FTD: on day 4, 5, 6 or 7, the close is up >= 1.25%% on volume higher than the "
                "previous session (same series). Market holidays are not sessions.\n")
        f.write("- Indexes: S&P 500 (^GSPC, primary), SPY, Nasdaq Composite (^IXIC); plus a variant "
                "where both the S&P 500 and the Nasdaq must give an FTD within 3 sessions.\n")
        f.write("- Trade: buy at the FTD close; sell after 30 sessions, or at the first close below "
                "the rally low. Cost 0.02%% per side. Also shown: a 3-month hold, no stop.\n")
        f.write("- Failed: a close below the rally low within 25 sessions.\n")
        f.write("- Placebo: the same trade on a random up day in the same dip (from the low to "
                "10 sessions after the FTD), 5,000 times.\n")
        f.write("- Verdict: %s\n" % RULES["verdict"])
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-news", action="store_true")
    ap.add_argument("--no-macro", action="store_true")
    ap.add_argument("--out", default=os.path.join(HERE, "ftd_free_data"))
    a = ap.parse_args()
    out = a.out
    os.makedirs(out, exist_ok=True)
    log("Rules written first: %s" % write_rules(out))

    # ---- prices
    px, problems = {}, []
    for name, sym in list(INDEXES.items()) + list(CONTEXT.items()):
        df, err = yahoo_daily(sym)
        if df is None:
            problems.append("%s (%s): download failed - %s" % (name, sym, err))
            continue
        bad = guard_daily(df, name)
        if bad:
            problems += bad
            continue
        df.to_csv(os.path.join(out, "prices_%s.csv" % sym.replace("^", "").replace("=", "")))
        px[name] = df
        log("  %-12s %s  %s to %s  (%d rows)" % (name, sym, df.index[0].date(), df.index[-1].date(), len(df)))
    for p in problems:
        log("  PROBLEM: " + p)
    if not all(k in px for k in SIGNAL_INDEXES):
        log("STOP: a signal index is missing; nothing computed.")
        sys.exit(1)

    vstart = {}
    for name in INDEXES:
        if name in px:
            vs = volume_start(px[name])
            vstart[name] = vs
            log("  real daily volume for %-8s starts %s" % (name, vs.date() if vs is not None else "never"))

    # ---- FTDs, every variant
    variants, all_rows, all_eps, logs = [], [], [], {}
    for name in SIGNAL_INDEXES:
        df = px[name].loc[vstart[name]:] if vstart.get(name) is not None else px[name]
        for dip in RULES["dip_sizes"]:
            for mode in RULES["low_modes"]:
                eps, ftds, daylog = find_ftds(df, dip, mode)
                seed = zlib.crc32(("%s|%s|%s" % (name, dip, mode)).encode())
                R, s = analyse(df, ftds, seed)
                tag = "%s | dip %d%% | low=%s" % (name, round(100 * dip), mode)
                s.update({"variant": tag, "index": name, "dip": dip, "mode": mode,
                          "from": str(df.index[0].date())})
                variants.append(s)
                if len(R):
                    R.insert(0, "variant", tag)
                    all_rows.append(R)
                for e in eps:
                    e2 = dict(e); e2["variant"] = tag
                    all_eps.append(e2)
                logs[(name, dip, mode)] = (df, daylog, ftds)
    # ---- 'both must agree' variant (S&P 500 FTD confirmed by a Nasdaq FTD within 3 sessions)
    for dip in RULES["dip_sizes"]:
        for mode in RULES["low_modes"]:
            df, _, f_sp = logs[("S&P 500", dip, mode)]
            _, _, f_nq = logs[("Nasdaq", dip, mode)]
            nq_dates = [f["date"] for f in f_nq]
            both = [f for f in f_sp if any(abs(np.busday_count(min(f["date"], x).date(), max(f["date"], x).date())) <= 3
                                           for x in nq_dates)]
            R, s = analyse(df, both, zlib.crc32(("both|%s|%s" % (dip, mode)).encode()))
            tag = "BOTH S&P+Nasdaq | dip %d%% | low=%s" % (round(100 * dip), mode)
            s.update({"variant": tag, "index": "BOTH", "dip": dip, "mode": mode})
            variants.append(s)
            if len(R):
                R.insert(0, "variant", tag)
                all_rows.append(R)

    V = pd.DataFrame(variants)
    for col in ("rank_vs_random_%", "avg_trade_2010+_%"):
        if col not in V.columns:
            V[col] = np.nan
    nvar = len(V)
    strict = 100 * (1 - 0.05 / max(nvar, 1))
    V["keeper_95"] = (V["rank_vs_random_%"] >= 95) & (V["avg_trade_2010+_%"] > 0)
    V["keeper_strict"] = (V["rank_vs_random_%"] >= strict) & (V["avg_trade_2010+_%"] > 0)
    V.to_csv(os.path.join(out, "ftd_variants_summary.csv"), index=False)
    EV = pd.concat(all_rows, ignore_index=True) if all_rows else pd.DataFrame()
    EV.to_csv(os.path.join(out, "ftd_events_all.csv"), index=False)

    # ---- era table (primary: S&P 500, 8%, close)
    prim = "S&P 500 | dip 8% | low=close"
    P = EV[EV["variant"] == prim].copy() if len(EV) else pd.DataFrame()
    era_tbl = pd.DataFrame()
    if len(P):
        era_tbl = P.groupby("era").agg(FTDs=("ftd_date", "count"),
                                       win_rate=("trade_%", lambda x: round(100 * (x.dropna() > 0).mean(), 1)),
                                       avg_trade=("trade_%", lambda x: round(x.dropna().mean(), 2)),
                                       failed_25d=("failed_within_25d", lambda x: round(100 * x.mean(), 1)),
                                       higher_3m=("ret_3m_%", lambda x: round(100 * (x.dropna() > 0).mean(), 1)))

    # ---- macro context
    macro = {}
    if not a.no_macro:
        key = os.environ.get("FRED_API_KEY", "").strip()
        if key:
            for nm, sid in FRED_SERIES.items():
                try:
                    s = fred_series(sid, key)
                    if s is not None and len(s):
                        macro[nm] = s
                except Exception as e:
                    log("  FRED %s failed: %s" % (sid, str(e)[:60]))
        if "CPI" not in macro:
            s = bls_cpi(os.path.join(out, "bls_cpi_cache.json"))
            if s is not None:
                macro["CPI"] = s
        for nm in CONTEXT:
            if nm in px:
                macro[nm] = px[nm]["close"]

    def macro_at(date):
        o = {}
        for nm, s in macro.items():
            if nm == "CPI":
                m = (pd.Timestamp(date) - pd.DateOffset(months=2)).to_period("M").to_timestamp()
                s2 = s[s.index <= m]
                if len(s2) > 12:
                    o["CPI yoy %"] = round(100 * (s2.iloc[-1] / s2.iloc[-13] - 1), 2)
                continue
            s2 = s[s.index <= pd.Timestamp(date)]
            if len(s2):
                o[nm] = round(float(s2.iloc[-1]), 2)
        return o

    # ---- dips context (primary variant episodes) + headlines
    key_nyt = os.environ.get("NYT_API_KEY", "").strip()
    cache_p = os.path.join(out, "nyt_cache.json")
    cache = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
    df_p = px["S&P 500"]
    dips = []
    prim_eps = [e for e in all_eps if e["variant"] == prim]
    for e in prim_eps:
        lowd, peakd = e["low_date"], e["peak_date"]
        after = df_p.loc[lowd:]
        rec = after.index[after["close"] >= e["peak"]]
        row = {"peak_date": peakd.date(), "low_date": lowd.date(),
               "drop_%": round(100 * (e["low"] / e["peak"] - 1), 1),
               "sessions_down": int(len(df_p.loc[peakd:lowd]) - 1),
               "sessions_to_recover": int(len(df_p.loc[lowd:rec[0]]) - 1) if len(rec) else None,
               "ftd_date": e["ftd_date"].date() if e["ftd_date"] is not None else None,
               "end": e["end_reason"]}
        if macro:
            mp, ml = macro_at(peakd), macro_at(lowd)
            for k in sorted(set(mp) | set(ml)):
                row["%s @top" % k] = mp.get(k)
                row["%s @low" % k] = ml.get(k)
        heads = []
        if key_nyt and not a.no_news:
            for b, en in ((peakd - pd.Timedelta(days=7), peakd), (lowd - pd.Timedelta(days=4), lowd + pd.Timedelta(days=4))):
                docs = nyt_headlines(b, en, key_nyt, cache)
                heads += [x["headline"] + ". " + x["abstract"] for x in docs]
            json.dump(cache, open(cache_p, "w"))
            row["top_headlines"] = " | ".join(h.split(". ")[0] for h in heads[:6])
        cause, _ = tag_cause(heads)
        row["cause_tag (rough)"] = cause
        dips.append(row)
    D = pd.DataFrame(dips)
    D.to_csv(os.path.join(out, "dips_context_SP500_8pct.csv"), index=False)

    # ---- bar-by-bar table from 2026-10-28 (check against TradingView)
    bar_tbls = []
    for name in ["SPY", "S&P 500", "Nasdaq", "QQQ"]:
        if name not in px:
            continue
        df = px[name]
        t = df.loc[NOV_TABLE_FROM:].copy()
        if not len(t):
            continue
        prev = df["close"].shift(1).loc[t.index]
        pv = df["volume"].shift(1).loc[t.index]
        tb = pd.DataFrame({"index": name, "date": t.index.date, "close": t["close"].round(2),
                           "change_%": (100 * (t["close"] / prev - 1)).round(2),
                           "volume": t["volume"], "volume_vs_prev": np.where(t["volume"] > pv, "higher", "lower")})
        if name in SIGNAL_INDEXES:
            for dip in RULES["dip_sizes"]:
                _, daylog, _ = logs[(name, dip, "close")]
                lg = {dd: (st, dy) for dd, st, dy in daylog}
                tb["state @%d%%" % round(100 * dip)] = [
                    ("%s day %d" % lg[pd.Timestamp(x)] if lg.get(pd.Timestamp(x), ("", 0))[1]
                     else lg.get(pd.Timestamp(x), ("-", 0))[0]) for x in t.index]
        bar_tbls.append(tb)
    B = pd.concat(bar_tbls, ignore_index=True) if bar_tbls else pd.DataFrame()
    B.to_csv(os.path.join(out, "bars_since_2026-10-28.csv"), index=False)

    # ---- report
    rp = os.path.join(out, "REPORT_FTD_FREE.md")
    with open(rp, "w", encoding="utf-8") as f:
        f.write("# Follow-through days - free-data study (research only, no orders)\n\n")
        f.write("Run %s. Rules: RULES_FTD_DREW.md (written before the download).\n\n"
                % dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
        f.write("## Data used (all free)\n")
        for name, df in px.items():
            f.write("- %s: %s to %s%s\n" % (name, df.index[0].date(), df.index[-1].date(),
                    (", real volume from %s" % vstart[name].date()) if vstart.get(name) is not None else ""))
        f.write("- Macro: %s\n" % (", ".join(sorted(macro)) if macro else "skipped"))
        f.write("- Headlines: %s\n\n" % ("NYT Article Search" if (key_nyt and not a.no_news)
                                          else "skipped (set NYT_API_KEY for headlines)"))
        for p in problems:
            f.write("- PROBLEM: %s\n" % p)
        f.write("\n## Every variant (%d tries; strict bar = %.1f%%)\n\n" % (nvar, strict))
        cols = ["variant", "n_trades", "win_rate_%", "avg_trade_%", "avg_win_%", "avg_loss_%",
                "failed_25d_%", "higher_3m_%", "rank_vs_random_%", "placebo_avg_%",
                "avg_trade_2010+_%", "n_2010+", "5000_to", "keeper_95", "keeper_strict"]
        f.write(md_table(V[[c for c in cols if c in V.columns]]) + "\n\n")
        f.write("Verdict rule (fixed before computing): %s\n\n" % RULES["verdict"])
        if len(era_tbl):
            f.write("## By era - primary variant (%s)\n\n" % prim)
            f.write(md_table(era_tbl, index=True) + "\n\n")
        if len(P):
            recent = P[pd.to_datetime(P["ftd_date"]).dt.year >= 2020]
            f.write("## Every FTD since 2020 - primary variant\n\n")
            f.write(recent[["ftd_date", "rally_day", "gain_%", "volume_vs_prev", "close", "rally_low",
                            "ret_6w_%", "ret_3m_%", "trade_%", "stopped", "failed_within_25d"]]
                    .pipe(md_table) + "\n\n")
        if len(D):
            f.write("## Every dip - S&P 500, 8%% (context)\n\n")
            f.write(md_table(D) + "\n\n")
            if "cause_tag (rough)" in D:
                g = D.groupby("cause_tag (rough)").agg(dips=("drop_%", "count"),
                                                       median_drop=("drop_%", "median"),
                                                       median_days_down=("sessions_down", "median"),
                                                       median_days_to_recover=("sessions_to_recover", "median"))
                f.write("### By rough cause (headline keywords - check by eye; small groups)\n\n")
                f.write(md_table(g, index=True) + "\n\n")
        if len(B):
            f.write("## Bars from 2026-10-28 (compare with TradingView)\n\n")
            f.write(md_table(B) + "\n")
    log("\nDone. Report: %s" % rp)
    log("Variants tried: %d. Keepers at 95%%: %d. Keepers at the strict bar: %d."
        % (nvar, int(V["keeper_95"].sum()), int(V["keeper_strict"].sum())))


if __name__ == "__main__":
    main()
