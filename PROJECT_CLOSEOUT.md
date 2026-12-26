# APEX / SATY / PROP — PROJECT CLOSE-OUT

This file records where the research finished, written so a fresh session can pick it up
without re-deriving anything. The working files live on Drew's machine in
a local work folder (WORK_2026_10): `FINAL_PLAN.md`,
`DISCOVERY_REPORT.md`, `RESEARCH_LEDGER.csv` and the round reports.

Constraints throughout: $5,000 total capital, trades NQ/MNQ, uses Lucid Trading for prop
evaluations, TradingView free plan (alerts work, data export does not), maximum loss
tolerance not yet decided.

## Verdict per strategy

| Strategy | Verdict | Key evidence |
|---|---|---|
| Vol-target core (QQQ, 200-day filter, TARGET_VOL 0.15, LEV_CAP 2.0) | **KEEP** | 12.14%/yr over 100 years, max drawdown -33.69%, Sharpe 0.91 for the rule as run (1% band, 0.25x rebalance threshold, cash interest, expense ratio, financing charged). Nothing is fitted. The earlier ~12.3% / -32% figure used a different year-count convention. |
| Core leverage dial (TARGET_VOL) | **0.15 kept** | 100-year: 0.15 -> 12.14% / -33.69% / Sharpe 0.91; 0.20 -> 13.82% / -40.22% / 0.86; 0.25 -> 15.21% / -42.36% / 0.85. QLD era 2006+: 0.15 -> 11.26% / -20.1%; 0.20 -> 14.00% / -26.4%; 0.25 -> 15.95% / -32.2%. More dial = more growth and deeper drawdowns, lower Sharpe. QLD and margin give near-identical results once the rebalance threshold is in place. |
| B5 Connors RSI(2) on SPY/QQQ (close > 200-day, RSI(2) < 10, exit when close > 5-day SMA) | **PAPER** | +$23.09/trade, ~$601/yr on $5,000, t 8.04. Edge halved after publication (+0.746%/trade before 2008, +0.382% after). Beats raising the core dial on Sharpe; core + B5 max drawdown -28.21%. Fails only the deflated Sharpe, by 0.005. Kill if the average trade is below 0 after 30 forward trades. |
| Williams volatility breakout (B1b) | RETIRED | Failed the pre-registered rules. |
| LucidFlex 50K, 1 account, coin flip, fixed 60/84 eval bracket | **DROPPED by Drew (2026-10-20)** | +$544/yr (2022 to mid-2024) up to +$3,989/yr (mid-2024 to 2026) at Drew's confirmed $90 evaluation / $90 reset. The profit comes from entries at the open, i.e. it pays off on movement. |
| Multi-account prop (independent coin flips) | RETIRED | Accounts take opposite sides on 24-35% of days, which is Lucid's banned hedging (automated detection). Same-direction versions lose money with 27-54% ruin. |
| ES/SPX APEX breakout engine (V40/V41) | RETIRED | -0.17 pts/trade even before costs, worse than random direction. 0 of ~37,000 settings significant in both halves. |
| Saty Phase Oscillator as a trade (dot, fall618, filters) | RETIRED | Best near-miss: fall618 / hold 10 days, placebo rank 96.9% vs 99% needed, and it failed on the S&P. |
| Saty as LEAPS entry timing | RETIRED | Buying on a fixed quarterly schedule beat every Saty trigger. Signal days sit in the bottom 0.1-14.9% of random days because implied volatility is high on them. |
| Saty ATR Levels / Pivot Ribbon / Volume Stack | RETIRED | 0 of 10 pass. The ATR trigger breakout is a significant *loser* in every era (t -2.2 to -3.9). |
| Intraday direction features (EMA/VWAP/MACD/RSI/Saty/opening bar, 5m to daily) | RETIRED | 0 of 51 single features and 0 of 8 combinations survive Holm correction; 0 of 3 beat the coin flip on the holdout. |
| Percentage-of-price prop brackets | RETIRED | +$551/yr vs +$1,785/yr for the fixed-point bracket. Lucid's rules are set in dollars. |
| 0DTE premium, intraday momentum, overnight drift, calendar effects, prop day-selection, prop playbook changes, diversified core, mirrored breakout (final round) | RETIRED | 0 passed. 0DTE condors win 81-86% but need 90.1% to break even. Every prop day-filter cut profit, because the prop book earns from how many evaluations it gets through. Keep the current prop playbook (K0). |
| Intermarket signals (credit, VIX term structure, dollar, copper/gold, rates, oil), F13 | RETIRED | 0 of 8 pass as a core filter; none predict next-5-day QQQ returns (Newey-West t between -2.48 and +1.81). |
| Regime atlas (dollar, rates, yield curve, credit, VIX, luxury vs needs, housing, goods, transports, volume, trend), F14 | REFERENCE ONLY | 1 of 90 conditions STABLE: capitulation volume (SPY volume > 2x its 50-day average on a down day) is followed by S&P returns +3.0% higher over 63 days, with a worse worst-5%. VIX > 25 (Nasdaq 63-day +6.1%) came close. Nearly every condition moves 21-day P(up) only between 57% and 73%, against a ~64% base rate. |
| QQQ 3-day dip buy in uptrend + low volatility (P-D), F14 | **PAPER** | Validation t 2.59, lockbox t 2.94, regime-matched placebo 99.4% in both windows, positive at 2x costs. Fails only the deflated Sharpe (0.34 / 0.55 vs 0.95). Negative before 2006. At 1% risk it makes about $60-80/yr on $5,000, roughly 9 trades a year. |
| Gamma regime, panic sizing, signal combination, COT retest, prop on ES, sector rotation, SVXY (F16-F22) | 0 of 20 pass; 3 NEAR-MISSES go to forward testing | G2 0DTE put spread (0.10 delta, 10:00 ET) only on positive-gamma days: profitable in both eras even at worst-side (bid/ask) fills, lockbox t 3.69, placebo 100%, but needs a >=95.2% win rate and got 95.5% / 97.6%. G4 follow the NQ opening move on negative-gamma days: positive in both eras and at 2x costs, lockbox t 1.39. W1 equal-weight signal score: beat the core's Sharpe in both windows (0.89 vs 0.76, 1.19 vs 0.94) with a smaller drawdown, but in the market only 28% of days. |

## Yardstick for any future intraday backtest

A planted one-bar look-ahead scores **t = 30-58**. Clean multi-timeframe features score
**t < 1.5**. Any intraday strategy reporting a strong direction edge should be assumed to
leak until proven otherwise.

## Bug classes found in this project (check new code for each)

1. Labels whose forward window crosses into the next trading day.
2. Threshold tuned on the same rows the model was fit on; precision_recall_curve off-by-one.
3. Close-only exits that hide intraday stop-outs; entry and exit on the same bar.
4. Timezone joins (ET vs CT) that still "match" ~85% of rows, so a coverage-% check cannot catch them.
5. Strike-level option tapes merged per minute, multiplying the rows.
6. SPX option strikes compared with ES prices without the ES-SPX price gap (~29 pts).
7. Fixed-dollar costs applied to old, low-price years; a PF above 1 next to a negative $ total is the tell.
8. Contract-roll handling: difference adjustment drives prices negative, and roll detection that picks overnight moves. Use ratio adjustment, with roll gaps taken from the NQ minus NDX basis.
9. Filters that silently fail to apply, so the "filtered" result equals the unfiltered one.
10. A derived position size of zero treated as a blown account (phantom fees).
11. Duplicated simulation loops, so a fix lands in only one copy.
12. Selection rules that reward doing nothing when every option is negative.
13. Higher-timeframe indicators read from the still-forming bar.
14. Independent random directions across prop accounts = hedging.
15. Pass tests that compare floats with a strict `>`: a 1e-16 difference once printed PASS. Require a material difference.
16. Missing data read as "condition false" (NaN > x is False): it fabricated decades of fake states before a series existed.
17. t-statistics on near-zero variance (every trade hitting the same stop): t = -1624 is a divide-by-epsilon, not evidence.
18. Rules judged on a handful of trades: report them as untestable instead.
19. Same-close fills. The leverage computed from close[d] was credited with the move from close[d] to close[d+1], i.e. it filled at the close its own signal came from. On the core (TV 0.15, 2006+), moving the fill one day later costs 0.45 pts of CAGR but 6.31 pts of max drawdown (11.26% / -20.11% -> 10.81% / -26.42%). Every published core figure is the optimistic one.
20. A "tidied" data URL that silently changed the bar size: Yahoo `range=max&interval=1d` returned ~monthly bars with no error, which gave a five-fold under-sized target leverage. Guard every live fetch on row spacing, row count and the price-to-average ratio.

## Final step

One final round finishes the project:
- corrected deflated-Sharpe rule;
- any discovery families not yet run;
- F8 0DTE premium;
- F9 volatility timing for the prop evaluation;
- F10 one post-hoc candidate, paper trading only;
- F11 the prop playbook (how the account is traded against Lucid's rules);
- F12 the vol-target core diversified across QQQ / bonds / gold;
- close-out files, including a "what was not tested and why" list: single stocks, crypto,
  forex, NQ-ES spreads, news/sentiment and order-book data (no data on hand).

After that round, **historical searching on THIS data stops** (the search itself continues with forward testing and new data sources). The only new evidence is
forward paper/live results, reviewed on **2027-01-18** against the expected ranges in
`PAPER_PLAN.md`.

## F23 result (2026-10-21)

The 8 videos teach an UNUSUAL-VOLUME (expansion) breakout scan, not contraction-to-expansion, and there are no performance claims. On his own named tickers the rule's 20-day median return is -1.9% (positive means come from single outliers such as the AMC squeeze). On S&P 500 stocks it was strong before 2016 only because of survivorship bias, then flat or negative; 0 of 24 variant-universe tests pass. Not tested: his preferred $300M-$2B small caps, because no survivorship-free small-cap data is on hand.

Side findings: the core's TARGET_VOL is 0.15 everywhere. G2's real live structure (XSP 1-wide = SPX 10-wide) stays positive at true 2x costs in both eras, unlike the tested 5-wide. G4 risks more than $100 per MNQ on 58% of trades (max $826), which is large for a $5,000 account.

**Correction (2026-10-21):** the first report of this finding mislabelled the columns. Its "2x" figures (+$4,037 / +$7,775) were base cost, and its "net" figures were gross. Corrected totals per SPX-size spread (divide by 10 for one XSP spread):

| Structure | Window | Gross | Base cost | True 2x cost |
|---|---|---|---|---|
| SPX 10-wide | DEV | +$7,397 | +$4,037 | +$677 |
| SPX 10-wide | LOCKBOX | +$11,625 | +$7,775 | +$3,925 |
| SPX 5-wide | DEV | +$2,145 | -$1,185 | -$4,515 |
| SPX 5-wide | LOCKBOX | +$4,743 | +$983 | -$2,777 |

Per XSP spread that is about +$12.62 to +$27.77 a month at base cost. The worst month was -$102, and the maximum drawdown -$216. The 2x margin in DEV is thin.

## F27-F29 results (2026-10-21)

| Family | Verdict | Key evidence |
|---|---|---|
| F27 free stock-anomaly pre-screen (Ken French + OSAP, long-only top portfolio minus market) | 0 of 7 pass, so **no Sharadar purchase** | Momentum, industry momentum, 52-week high, SUE, announcement return, short-term reversal and small x momentum each earned +6.6% to +10.8%/yr in 1963-2004 and about nothing after. The best post-2004 t was 1.18; the break-even cost was at most 2.2%/yr. |
| F28 B5 on 13 ETFs | **RE-CHECK** | Passes (a), (b), (c) and (e); fails DSR, like B5. Failed clause (f), "more $ with no worse drawdown", but $/yr divided by max drawdown is better than B5's in every era (0.65 vs 0.57, 0.64 vs 0.48, 1.67 vs 1.12). Clause (f) was worded badly, so it is re-judged at matched risk. About 45 trades/yr vs about 12 for B5. |
| F29 core rule on Bitcoin | RETIRED | Beat the core's Sharpe in every window, but placebo rank was 72-88%: a circular shift of its own leverage series earned nearly as much. The gain is exposure to BTC's 54%/yr rise, not timing. |

**F28 re-check (2026-10-22): does not beat B5.** The 13-ETF book was scaled to 0.2027x, chosen on DEV only to match B5's drawdown. Its Sharpe is higher in both later eras (VAL 0.34 vs 0.22, LOCK 0.67 vs 0.63), but LOCKBOX $/yr is $177 vs $183, and the rule needed both. Drawdown is not monotone in position size, because cash limits how many trades are open at once. B5 stays SPY/QQQ only.

**F30 B5 traded with options, screen only (Black-Scholes, one IV per day from the action-day close VIX/VXN, no skew).** Implied volatility falls 1.1-1.8 points between entry and exit.
- V1, buying a ~0.50-delta call (30+ DTE), loses to plain shares in every era. Option edge t is -10.7 to -16.8. **RETIRED.**
- V2, selling a ~0.30-delta 5-wide put spread (7+ DTE), passes the lenient gate: option edge +$6.05/trade (t 2.06) in VAL and +$17.84 (t 4.24) in LOCK, and positive at 2x costs. But DEV is negative (edge t -2.63, 2x total -$2,483), and DEV max drawdown is -$3,657, too big for $5,000.
- The result depends on the IV convention: two earlier, wrong conventions gave the opposite sign. Real quotes are needed.
- Drew's ThetaData account is the free tier: EOD quotes from 2024-01-02 only. Standard is $80/month, history from 2016. The subscriber agreement requires deleting the data within 30 days of cancelling.

**F30B real quotes (2026-10-22): V2 RETIRED.** Tested on 124 real quoted trades, 2023-08 to 2026-10, from the free ThetaData tier.
- On real XSP quotes the bid-ask spread is 202% of the credit collected, and the trade makes -$0.56 per trade. Priced as SPXW / 10, it showed +$39.77.
- The Black-Scholes screen tracked real P&L (correlation 0.71) but overstated it by $31.69 per trade (t -4.33).
- **The same scaling (SPX / 10) priced G2 for XSP, so G2 must be re-checked on real XSP quotes.**

**B5 inside one account:** B5's $23.09/trade and $601/yr were margin numbers (2.0x cap). Capped at cash, they are $20.47 and $533. B5 fires when the core is already fully invested: median core leverage on B5 signal days is 0.98x, and 44.8% of signal days leave no cash. Inside one $5,000 cash account with no margin, B5 earns $94 / -$19 / $20 a year (DEV / VAL / LOCK).

**F31:** FOMC days are G2's best days ($5.13/trade, 100% win rate, vs $1.42 on other days). The filter "skip G2 on FOMC and CPI days" is rejected.

**2026-10-23 round:**
- **F31 pre-FOMC drift:** FAIL (VAL t 0.64, LOCK negative, placebo 72.7%).
- **F32 macro regimes:** no regime state lost money for any of our books. Two rotation strategies were tested:
  - V1, an Investment Clock rotation (2004 mapping), failed;
  - V2, the core moved to cash in stagflation, failed.

  Both had a worse Sharpe than the plain core in VALIDATION and LOCKBOX.
- **G2 vehicle:** CBOE publishes a real XSP chain. In the one snapshot taken, XSP's bid-ask spread was 133% of the credit, against 48% for SPXW / 10, while G2 can absorb only $1.20-2.02 of extra slippage per spread. XSP looks non-viable; the G2X_* forward keys will settle it. The SPX 10-wide version is possible from about $20k: $126-278/month at base cost, $21-140/month at 2x, max drawdown -$1,470 to -$2,626.
- **Capital plan, one margin account:** adding every paper strategy to the core raises return about 22% and drawdown about 60% (VAL at 2x on $5k: core alone $749 at -20.1%, everything $914 at -32.2%). Only the core is proven.

**Benchmarks (2026-10-23):**

| Book | 100-year total US market, 1926-2026 | Since 1999, real QQQ |
|---|---|---|
| Buy and hold | 10.26% / max DD -84.07% | 10.73% / -82.96% |
| Core 0.15 | 12.14% / -33.69% | **8.95%** / -20.11% |
| Core 0.20 | 13.82% / -40.22% | 10.41% / -26.38% |
| Core 0.25 | 15.21% / -42.36% | 11.47% / -32.24% |
| Core 0.30 | 15.81% / -46.23% | 12.59% / -37.17% |

- Since 1999, the core at 0.15 earns less than buy and hold. Its edge there is crash depth (about -20% vs -83%) and time underwater (42 vs 179 months). Only the 0.25-0.30 dials beat buy and hold's return in both series.
- Run on SPY instead of QQQ (1999-2026), the core makes about 1.6 points a year less.
- Tax drag in a taxable account is 1.5-2.5 points of CAGR. An IRA using QLD for the leverage matches the margin version within 0.1 point.

**Execution and financing (2026-10-25):**
- **Near-close decision:** deciding at 15:40 ET and filling at that day's close recovers 80% of the next-day drawdown gap (2010+, NQ intraday as a proxy for QQQ: next-day 11.96% / -26.42%, near-close 12.72% / -21.35%). The live 14:40 CT alert uses it. The window excludes 2000-02 and 2008.
- **Margin vs QLD:** margin only beats the QLD route below a 1.90% borrowing rate. Brokers charge 5.25% (Robinhood Gold) to 12.7% (E*TRADE) for balances under $25k; a flat 12% costs 0.89 pts of CAGR. Use the QLD route in a cash account.

**B deep-dive (2026-10-27, realistic fills):**

| Book | 1999+ CAGR / max DD | 2010+ CAGR / max DD | $5k + $500/mo, 1999+ | $5k + $500/mo, 2010+ |
|---|---|---|---|---|
| Buy and hold QQQ | 10.73% / -82.96% | 19.45% / -35.12% | $2.09M | $675k |
| Core 0.25 QLD | 11.66% / -32.65% | 17.22% / -32.65% | $1.86M | $607k |
| Core 0.30 QLD | 12.94% / -35.26% | 19.15% / -33.37% | $2.47M | $747k |
| Old plan as written (75% engine at 0.15, 25% SGOV, never moved) | 7.42% / -15.97% | 9.84% / -15.97% | $688k | $278k |

- **The Saty-dot reserve rule never existed in the code.**
- **Core 0.25 lost to buy and hold in 17 of 28 years.** Its edge comes from 2000-02 (-20% vs -83%) and 2008 (-31% vs -78%).
- **1987-style shock:** at the leverage 0.25 held on 1987-10-19 it loses 29.3% that day, with a -49.4% drawdown to Dec 1988 (100-year series).
- **QLD drag vs 2x QQQ daily:** mean -3.97%/yr.
- **Dial plateau:** Sharpe is flat across 0.22-0.28.
- **Sharadar for F35/F36:** Prices with full history costs $39/month. Derived results may be kept after cancelling.

**F41 midterm elections (2026-10-31): INFORMATION ONLY.**
- **Total US market, 25 midterms from 1926:** the 12 months after election day averaged +18.08%, against +10.18% for the same early-November start in the other three years of the cycle. Non-overlapping t 2.37, permutation rank 97.9%, and it held after the 1968 Almanac (+8.69 pts).
- **Nasdaq Composite (13 events):** +25.96% vs +9.24%, rank 99.2%.
- **S&P 500 (14 events):** t 1.81, rank 89.3%, so it fails.
- **Midterm years are rougher:** average max drawdown inside the year is -19.2% vs -15.6% for all years, and the year's low came before the election in 80% of cases.
- **Not traded:** there is no multiple-testing correction for a 60-year-old public claim.

**F36 data limit:** 8-K Item 2.02 starts 2004-08-23, and its predecessor Item 12 starts 2003. Before that, earnings 8-Ks were voluntary, so F36 events need a window starting 2003.

**Midterm LEAPS (2026-11-04): NO SPECIAL EDGE.** 13-month calls bought the day after each of 25 midterms (model-priced, with the real-vs-model correction applied; 320 of 500 observations use a 1.1x realised-vol IV proxy):
- **ATM, 12 months:** mean +152%, median +50%, profitable 19 of 25, worst case a total loss.
- **0.80 delta, 12 months:** profitable 21 of 25, worst -90%.
- **Same-season control:** t passes only at 6 months (2.04 / 2.39), and the random-date ranks are 61-77%. The gains come from holding calls in a rising market, not from the midterm.
- **Paper books opened 2026-11-04:** MIDTERM_LEAPS (fractional, real CBOE quotes), MIDTERM_QQQ, MIDTERM_QLD.

**Rolling 10-year scorecard, verified engine:**
- **100-year series:** core 0.30 made more money than buy and hold in 89.5% of windows, and had a smaller crash in 54.3%.
- **QQQ era:** 56.4% and 77.3%.
- **Core 0.15 in the QQQ era:** 13.7% and 99.5%.
- **Core 0.30 since 2003 (verified):** 15.32% / -35.26%, vs buy and hold QQQ 15.90% / -53.40%.

**Adaptive-winner test (2026-11-04): FAIL.** Three walk-forward rules chose month by month from a menu of eight (QQQ, SPY, core variants, TLT, gold, bills).
- **A2 (best trailing 12-month return):** placebo rank 51.8%.
- **A3 (re-tune the core's dial and trend length each January):** placebo rank 50.3%. Random settings averaged 12.65% CAGR against the rule's 10.10%.
- **A1 (best trailing 36-month Sharpe):** degenerate. It always picks T-bills; the sanity rule caught it.
- **Open:** the equal-weight-menu control showed the best Sharpe and the shallowest drawdown. But the full-window table mixes start dates (about 21 to 31 years by row), and its core 0.30 row (10.73% / -42.32%) does not reproduce the verified 12.94% / -35.26%. Reconcile before believing either.

**Correction (2026-11-03): Drew is NOT trading real money.** Everything is paper/forward testing only, and no real orders are placed. The "live choice" below is the core setting that gets paper-tracked; it is not an order.

**Core setting chosen for testing (2026-11-02): TARGET_VOL 0.30, QLD route.**
- Realistic fills, since 1999: 12.94% / -35.26%.
- 1987-style day: -34.82%, because it held 2.0x then.
- It lost to buy and hold in 16 of 28 years.

**LEAPS as the core's vehicle: NOT AT THIS ACCOUNT SIZE.**
- The borrowing rate built into the options (from put-call parity) is 4.77%/yr. That is far below margin (12%) but slightly above QLD's measured drag (3.97%).
- One 0.80-delta QQQ LEAPS costs about $15,400.
- Hitting the core's targets within +/-0.15x needs about $365k.
- Black-Scholes underprices real LEAPS by 5.7% of mid on average (9.7% at 0.75-0.90 delta).

**G4 paper (2026-11-03):** 9 trades, -$533, 1 win.

The first G2 forward trade was voided because pre-edit code opened an SPX 5-wide spread and the close job priced it as an XSP 1-wide. The wing width now comes from the logged strikes, and a mismatch voids the trade.

## Restore after the PC failure (2026-11-26 to 2026-11-28)

- The Windows SSD failed and the local project folder was lost (OneDrive had stopped syncing). 128 files were recovered from the old Claude Code session history (2026-10-27 to 2026-11-07), including the whole live core stack. Data and ledgers were not recoverable.
- **GATE 1 (blended fills) cannot run:** the record's "realistic" rows blend next-day fills before 2010-06-07 with a 15:40 ET near-close decision after, built from NQ 1-minute data (`nq_1min_deep_v2.csv`) that was lost. Those rows are **RECORDED, NOT RE-VERIFIED**.
- **GATE 1b passed:** with next-day fills everywhere, the recovered engine and an independent rebuild take identical positions on all 6,947 days (same 154 / 180 trades) and agree to 0.0013 pts/yr once both charge the same costs. Next-day-only results, data to 2026-10-20: core 0.30 QLD 12.24% / -41.45% (1999+), 17.90% / -41.45% (2010-06-07+). Buy and hold reproduces exactly.
- **Known conservative bias:** the verified engine charges QQQ's 0.20% expense on top of prices that are already net of it (about 0.1-0.2 pts/yr). Kept unchanged; no trade differs.
- **Execution matters:** deciding at 15:40 ET (recorded 12.94% / -35.26%) vs a day late (12.24% / -41.45%) is about 6 points of drawdown. The live 14:40 CT alert uses the near-close decision with live quotes.
- Paper system restarted at the 2026-11-27 close (opening rows only). The options-data books (G2, G4/B5/QV2 gamma checks, midterm LEAPS) are paused: CBOE's free feed now refuses automated requests, and spoofing it is not allowed.

## F57 follow-through day (FTD) re-entry (2026-11-28): LOSES

- O'Neil/IBD rule, pre-registered in `RULES_FTD.md`: correction >= 8% below the 63-day high; day 1 = first up close after the low; the low must hold; FTD = day 4-7 close up >= 1.25% (or 1.7%) on higher volume than the day before. Real volume from 1984 (Nasdaq), 1970 (S&P 500), 1999 (QQQ).
- Event study: after a Nasdaq FTD the market was higher 3 months later 70% of the time, but 59% failed (closed below the rally low). Against random up days inside corrections, FTDs ranked 2.3% (needed 95%).
- Buying back at 1x on FTDs while the core is OUT, $5,000 at dial 0.30, next-day fills: since 1999 $82,071 (10.63%/yr, worst -63%) vs plain core $98,267 (11.35%/yr, worst -41%); since 1984 $437,840 vs $613,367. Worse on return and Sharpe in both halves. A labelled fix for a peak-reset flaw still loses ($94,304 vs $98,267; rank 0.9%).
- Verdict: not used. FTDs stay information only.

**F57 follow-ups (2026-11-30 to 2026-12-01):**
- Data audit (R5): every series traces to a named free download (Yahoo, BLS, Ken French); repeat downloads match to the cent; the NYSE calendar is exact (9/11, Sandy and other closures correctly missing); volume behaves like real data (the day after Thanksgiving is lower in 56 of 57 years). Yahoo has three bad S&P 500 volume days (2011 filler values, 2018-02-20, 2023-05-24); none touches an FTD result. Volume levels differ from TradingView's by source, but the higher/lower direction matched every day checked.
- Any day vs a dip (S&P 500 since 1970, 30-session hold): any day +1.04%, a random up day in an 8% dip +1.13%, an FTD +0.38%.
- "Day 4 or later" (R6), chosen after viewing 2020-2026 charts, so tested on unseen 1970-2019 with days 4-15 and a reset after day 15: 61 trades, 49% won, -0.13% average, -$399 on $5,000 per trade, rank 14.7% vs random up days (needed 95%); any day +0.97%. **FAILS.** 2020-2026 (already seen): 8 trades, 6 won, +$2,446; holding SPY from 2020-01-02 turned $5,000 into $12,406 with dividends. As a core re-entry, 1999-2019: plain core 0.30 $31,024 / -41%; with day 4-15 buy-backs $17,683 / -70%; with day 4-7 buy-backs $24,328 / -55%.

## R7: video study, track record and dynamic-market study (2026-12-01)

- Second-source check with FRED: S&P 500 closes match on 2,510 of 2,512 days; the Nasdaq matches exactly since 2010 (small differences in the 1980s and 2000-2004).
- Video "Figuring Out Money", recorded 2026-11-30: 39 claims checked against 39 distinct frames: 26 true, 5 partly true, 4 false (oil spikes before "pretty much all" bear markets: 1 of 8; "S&P down 49% in 2022": it was 25.4%, the 49% was the semiconductor fund; oil's 12-month change "over 100%": peak +81%; SMH "in a bear market every year since 2018": not 2019, 2021, 2023), 4 not checkable with free data.
- His rules, tested his way: two hold (the biggest up days come in bear markets; a falling Nasdaq 10-day average means higher volatility); two have some support with many false alarms (staples beating the S&P; energy leading: 9 signals since 2000, next-year S&P -0.8% vs +7.8%); the rest show no edge or too few cases.
- Track record, 124 videos (2025-12-02 to 2026-12-01): only 8 firm dated calls; right 4/8 after a week, 3/7 after a month, 5/6 after 3 months, about what "always up" scored that year. His "bull strong / bear strong" labels predicted volatility, not direction (next 3 months -0.35% after "bull strong", +3.36% after "bear strong").
- 12-month rate of change as a rule, real QQQ since 2000: $5,000 -> $144,347 vs $79,440 for the core, but worse than the core since 2020 and over the last 5 years. **Not yet verified on identical fills and costs (queued as R8).**
- Walk-forward "switch each year to the recent winner", 1976-2026: 11.8%/yr vs 13.4% for always using the core (Sharpe 0.60 vs 0.67). **Fails.**
- Data note: Yahoo's evening S&P 500 volume is a first estimate (2026-11-30 went from 4.57B to 6.78B overnight), so a live volume rule at the close uses unfinished numbers.

## R8: the 12-month rate of change, verified on the same footing (2026-12-01)

Same fills (next-day), dial, route, costs and cash rate for every row.

| Rule | QQQ 1999+ | S&P 500 1976+ |
|---|---|---|
| Core (200-day band) | 11.09%/yr, Sharpe 0.56, $5,000 -> $82,777 | 9.33%, 0.52, $467,837 |
| 12-month change > 0 | 13.56%, 0.61, $149,200 | 10.88%, 0.57, $962,009 |
| Core OR 12-month says in | 14.23%, 0.63, $174,487 | 12.17%, 0.61, $1,729,525 |

- **Passed the pre-registered bar** (beats the core on return and Sharpe in both series, >= 50% of rolling 3-year windows): "12-month change > 0" and "core OR 12-month". Information only: the T-bill version (47% of QQQ windows) and "both must agree" (lower return).
- The edge is not one crash. It comes from choppy years when the 200-day rule whipsawed: 2005 (+27 points), 2010 (+23), 2016 (+20), 2011 (+17). 2008-09 went the other way (core +40.9% in 2009 vs +14.5%).
- **Weak spot:** since 2020 the core is better (17.6% vs 16.7% a year; worst drop -30.8% vs -37.6%). The 12-month rule left late in 2022 and came back late in 2023. It wins every January start from 2001 to 2015 and none from 2016 to 2023.
- The idea has independent support: 12-month time-series momentum is a long-documented effect in published research, so this is not a pattern found by searching.
- Correction to R7: days matching all 10 of today's conditions form 12 separate episodes; counted once each, the next 30 sessions averaged +1.76% (9 of 11 up), not -0.27%.
- 2026-12-01: the rules disagree. The core is OUT; the 12-month rule is IN (QQQ +8.7% over 12 months).

## R9-R10 (2026-12-02)

- **Channel study, 50-video sample** (every video Dec 2025 - mid-April 2026, then one about every 3.5 weeks to 11-27): facts 85% true, 13% partly, 2% false (893 checkable claims). Direction calls right 47.6% after 21 sessions vs 60.7% for "always up"; his index "down" calls right 5 of 17 (the index rose +1.85% on average in the following month). His volatility observations hold (after a -3% S&P day, a +2% day within 10 sessions 64% vs 20% normally; VVIX above 110 came before wider daily ranges, 1.73% vs 1.25%). None of his direction rules passed; "tight bands lead to big moves" was backwards.
- **Overnight box (Instagram reel), 47 days of free Yahoo NQ data only:** tap rates reproduce (upper-half open reached the overnight high 81.0% vs his 80.8%). One MNQ, after costs: 46 trades, 63% won, +$3,055.50, worst drop -$366.50, beat 99.4% of random-direction runs. **Not a keeper yet:** too few days; years of free Dukascopy minute data are downloading.
- **Volatility caps on the core** (QQQ 2007+): plain core 14.93% / -41.5% / Sharpe 0.673; cap at 1.0x while VVIX > 110: 13.01% / -39.8% / 0.634 (costs about 2 points a year); cap for 10 sessions after a -3% S&P day: 14.89% / -41.5% / 0.682 (helps only after 2016). **Neither is a keeper.**
- **Weather switch** (12-month rule after 3+ core switches in 12 months, else the core): QQQ since 2000-12-19 15.64% vs 12.18% core and 15.33% 12-month (Sharpe 0.696 vs 0.596 / 0.672); S&P 500 since 1976 9.76% vs 10.88% for the 12-month rule, and since 2016 10.43% vs 11.80% for the core. **Not a keeper.**
- Live downloads now use an honest client name (Yahoo accepted it). Paper books "12-month > 0" and "core OR 12-month" opened 2026-12-02 at QQQ $666.26, 94% invested; the core is out.

## R11 and the overnight box on 12 years (2026-12-03)

- **His scenarios scored his way** (50-video sample): 68 "if X then Y" scenarios plus 86 calls. 52 triggered, 44% reached the target. 25 were tradable (had a stop): 12 wins, 5 stopped, 8 timed out, +4.71 R in total (+0.19 R a trade). That beat 92.9% of same-geometry random runs (needed 95%), and the hit rate was below random dates (44% vs 53%). **Not proven.**
- **Layers** (102 tests listed in advance, strict bar 99.951%): his calls were right 56% when they agreed with the core and 36% when they disagreed (rank 91.6%, not passed); a confluence score of his signals did not predict 1 or 4 weeks. The 10 tests that passed are all about volatility, none about direction (e.g. VIX3M/VIX below 1.0 came before a much more volatile next week).
- **Overnight box, Dukascopy Nasdaq-100 CFD 1-minute, 2014-10-27 to 2026-12-01** (3,789 days, checked against Yahoo NQ=F on 47 shared days): (corrected in R12, which removed 631 Sundays and 115 US holidays the Dukascopy files contain) box levels are **not** reached more often than random levels at the same distance (overnight high after an upper-half open 80.7% vs 80.2%; overnight low after a lower-half open 76.5% vs 74.7%). **The trade loses:** one MNQ, after costs, -$6,569.95 over 3,026 trades (+$995.05, $0.33 a trade, before costs), worst drop -$12,708; lost every year 2014-2024; +$5,614.39 over the last 2 years; 82.7% vs random-direction trades (needed 95%). **Not a keeper.** The earlier +$3,055.50 on 47 days came from this recent good stretch.
- Forward jobs (information only): a daily check of his new videos, and a Sunday forecast card that scores itself.

## R12: the adaptive ("breathing") overnight box (2026-12-03)

- Six adaptive versions written down before testing (volatility-sized stop, 9:45 confirmation, break-even stop, skip big gaps and news days, trade with the trend, VIX above its 1-year median). **None made money after costs over 12 years**; the best (skip big gaps and news days) was -$1,055 after costs (+$5,152 before). Almost all lost every year through 2024 and made money in 2025-2026.
- Walk-forward (each year, the version with the best previous 3 years): +$1,667.87 over 852 trades in 2018-2026, but -$1,891.11 through 2025; one pick in 2026 made the whole profit. Lost in the first half; 84.4% vs random-direction trades (bar 99.286%). **Not a keeper.**
- The trade lost most on big gaps and on CPI and jobs-report mornings. Costs ($2.50 a trade on MNQ, about 1.25 points) are many times the edge before costs (about 0.17 points a trade), so full-size NQ's lower costs would not rescue it either.
- Data lesson: Dukascopy files include flat Sunday bars and quotes on US market holidays; keep NYSE trading days only.

## R14-R16: the NQ "9:29 fair price" futures trader, tested against Tradeify Select (2026-12-06 to 12-07)

- His method (from all his transcripts, 24 chart rules + 9 account rules with quotes in RULE_AUDIT.md): the zone is the body of the 9:29 one-minute candle (8:29 before 8:30 news); trade only back toward it; enter on a displaced candle (a close beyond the last opposing candle's low/high); target the zone, 1:1 or 1:2 when 100+ points away; no new entries after 11:00; 2 NQ risking $1,500-$2,000; "layers" accounts a few candles apart instead of copy trading.
- His example trades are real: 29 of 31 match real NQ futures bars. His 31 trades average +12.5 points before costs, but with only 31 trades the uncertainty is about +/-22 points a trade.
- Tradeify Select rules (help center, pasted 2026-12-07): evaluation 25K target $1,500 / 50K $3,000, end-of-day drawdown $1,000 / $2,000 enforced in real time, no daily loss limit, 40% consistency (min 3 days), max 10 / 40 micros; funded has no consistency, Daily path (buffer $1,100 / $2,100, daily limit $500 / $1,000, caps $600 / $1,250) or Flex (5 winning days, 50% of profit up to $1,250 / $2,500); floor locks at start + $100; 90% split; MNQ $1.82 and NQ $5.76 round trip; no activation fees; max 15 Select evaluations per 30 days, 5 funded at once.
- Account math (simulator verified against theory with fair coin flips: pass 22.8% vs 22.3%; buffer reached 34% / 35%; paid after the buffer $901 / $1,787): at DEC prices a zero-edge trader is roughly break-even per account (25K slightly negative, 50K slightly positive) before commissions. A real positive edge is needed; the 50K, 40%, Daily path, consistency-fit size needs about +1.2 to +1.9 points a trade before costs.
- Backtests on Dukascopy NQ 1-minute 2014-2026 (NYSE days; matched Yahoo NQ=F on overlapping days), $2.50 a trade: every coded version loses after costs in both halves. Audited rule -1.39 points a trade (-$19,550); close at 11:00 +0.28 (-$7,215); displaced-candle rule with unlimited layering -0.61 over 61,835 trades (over-trading: costs $154,588); V3 copied from his own days (3.8 trades a day) -1.57 set-and-forget (-$65,658) and -0.99 closing at 11:00 (-$52,030); a swing-break reading -$11,555 to -$25,422. Leads found after the fact, not yet tested fresh: the 8:29 news-day zone (+5.46 points a trade in R15) and entries in the first 30 minutes after the open.
- No Tradeify Select setup beats its fees with our coded versions of his rule. Next: test it as an adapting strategy (version chosen monthly from the previous 6 months), per Drew's view that it works in stretches of about 6 months.

## R17-R21: Drew's displacement method on real NQ futures (2026-12-07)

- **R15-R18 were a wrong implementation** (Drew's Dec 2-4 chart audit): CFD prices 25-60 points off, a 7:49 CT trade, entries one candle late, invalid and missed displacements, trades too close to the fair price, a fixed 25-point stop, a stop after 3 losses. R19 rebuilt everything on real NQ=F 1-minute futures in Central Time.
- **R20:** the displacement code matched Drew's Dec 2-4 marks (8 trades, none of 4 no-trade bars). The fair price was **not** stronger than other pre-open levels: after a 100+ point stretch, back by 10:30 CT on 27% of days vs 26% (12 years, rough feed); touches bounced 49% vs 52%. Out of 100 trades aimed at the fair price with a 25-point stop, wins vs the break-even number: NQ=F 13 vs 25; ES 18 vs 20; ES with a true displacement 20 vs 19 (113 trades in 45 days); 12-year feed 16 vs 19.
- **Best version, "one trade per push", 1 NQ, 25 / 37.5:** +$4,212 on 50 trades, Nov 9 - Dec 1 (15 days); real ES +$985 over 45 days; beat 94% (NQ) and 65% (ES) of random-direction runs; 12-year feed -$106,689. **R21:** Nov 23 - Dec 4 alone, 28 trades, 21 wins out of 100 vs 41 needed, -$6,941, so the +$4,212 came from Nov 9-20. Simon's stricter candle (body bigger than the previous candle's whole range) was no better. Prop math on reused days: 50K Flex +$1,932 an account (NQ=F), +$25 (ES), -$42 (12 years).
- **Drew's chart audit of the Dec 3, 4 and 7 log (11 trades, 4 wins, -$673.36 on 1 NQ):** (1) all three opening-continuation trades show entry and exit in the same minute, and on Dec 4 the chart never came back to the stop: suspected check of the entry candle's own high/low; (2) Dec 3 10:07 is not a displacement (it closed under the 10:06 red candle at the top); 10:12 is; (3) Dec 7 9:54 and 10:06 missed, 10:51 after the 10:30 cut; (4) Dec 7 fair price 15.75 points off Drew's chart (Dec 3 and 4 within 1.5); (5) Dec 4 9:10 skip (the 9:07 wick not cleared); (6) four displacement trades went 32-38 points against before moving 35-90 points the right way, so the 25-point stop sits inside normal noise. R22 fixes and tests four stop versions fixed in advance, all risking about $500.
- **Drew's marks (answer key):** Dec 3 8:31 L keep, 8:45 S keep, 9:01 S keep, 9:36 S keep, 10:07 S skip, 10:12 S keep; Dec 4 8:31 L keep, 8:36 S keep, 8:51 L keep, 9:10 L skip; Dec 7 8:31 S keep, 8:34 L keep, 9:54 keep, 10:06 keep (body 69%), 10:47 L keep (Drew corrected 10:51 to 10:47: it closed above the two red candles before it; entries to 11:00 CT).
- **R22 (2026-12-07):** the feed matches Drew's chart on Dec 3-4 within 1 point (Dec 4 8:31 low 27,172 vs his 27,175). Drew's Dec 7 "8:29" numbers are the feed's 8:28 candle; the feed's 8:29 closes at 26,599.25 (same on NQ=F and the December contract), awaiting Drew's reading. The same-minute exits were a time label, not a bug; trades are now named by the candle they entered on, and a candle touching both stop and target counts as unknown (Dec 4 8:30 long). The best candle fix (the close must clear the wicks of the last 3 candles) drops both of Drew's skips and takes 12 of his 14 keeps. Four stop versions fixed in advance, NQ=F Nov 9 - Dec 7 (19 days) / Nov 9-20 / Nov 23 - Dec 7 / ES 45 days / % of random runs beaten: V1 1 NQ 25/37.5 +$6,554 / +$7,464 / -$910 / -$3,499 / 97.7%; V2 5 MNQ 50/75 -$2,902 / -$2,994 / +$91 / -$5,523 / 70.5%; V3 swing stop, 1.5x target -$1,701 / +$867 / -$2,568 / -$2,793 / 57.8%; V4 swing stop, target fair price -$337 / +$1,112 / -$1,449 / -$1,800 / 79.8%. **None passes** (bar 99%, 4 versions); wider stops survive the 32-38 point moves but lose more elsewhere.
- **Drew's answers (2026-12-08):** 10:06 counts (break of structure matters more than the exact body percent); drop "one trade per push": every new break of structure toward the fair price adds another entry on a separate account, until price gets back to the fair price. R23 tests that as layers (account 1 takes each push's first entry, account 2 the second, up to 5), then freezes the rule for the forward test.

## Vest Markets vs prop firms, from a trader's 3 videos (2026-12-13)

- Vest sells test accounts on its own Nasdaq perpetual (NAS100-PERP, paid in USDC, priced off the cash Nasdaq-100, not CME NQ). 50K: $850 list ($765 with the trader's code, which pays him a commission), 10% target, 6% fixed drawdown, 80% split, no daily limit, consistency or minimum days, payouts any time within 24 hours; at most 100 test and 10 funded accounts per person. The full Terms of Service could not be read, so bans on all-in or hedged-across-accounts play are unknown.
- Zero-skill check (net per account): one all-in trade at $765 +$75 to +$95 (the fixed floor is worth 80% x $3,000 = $2,400 per funded account; one funded account costs $765 / 0.375 = about $2,040); at the $850 list price +$43 to -$47; Drew-style trades (25 / 37.5, 1 NQ size) -$302 to -$746, vs Tradeify Select 50K -$28 / -$43. The cash index has no 8:29 CT candle and sat 13 to 51 points from NQ=F over Dec 7-11; Vest's fee is about 1.3 points a round trip plus an unpublished spread, vs 0.79 points on NQ. **Not a venue for the NQ fair-price method.**

## Combined round (2026-12-18): core buttons, R23 freeze, course 1

- **Core buttons:** the headline now says "HOLD NOW" (what to hold after the 0.25x rule, not the raw target), with two answers on top: core 0.30 (100% SGOV at the Dec 17 close) and core OR 12-month (94% QQQ / 6% SGOV, target 0.88x, HOLD). Early-close days decide 20 minutes before that day's close (a new 11:40 AM CT job). Honest client name in every downloader. Paper books charge 0.02% per trade, and an IN/OUT flip always trades. A weekly Sunday backup goes to the internal Seagate and OneDrive (upload confirmed).
- **Same footing, every row from 2000-03-08 to 2026-12-17:** core 0.30 10.82% / -41.45%; core OR 12-month 13.87% / -41.91%; QQQ 7.61% / -82.96%.
- **R23 (NQ, Drew's answers):** the candle rule (wick clear of the last 3 candles, body 60%, close beyond the last 2 opposite candles) takes 12 of Drew's 14 keeps and none of his skips. Layers (a new account per break of structure until fair price, up to 5): V1 (1 NQ, 25 / 37.5) -$634.08 over 189 trades on 27 NQ=F days (Nov 9 - Dec 17), beat 74.9% of random runs (needed 98%); Nov 9-20 -$1,697.76, Nov 23 - Dec 17 +$1,063.68. V4 (swing stop, fair-price target) -$15,641.95. Both lose on ES. **Not an edge.** Frozen as version 1 for the forward paper test from 2026-12-21; verdict no earlier than 2027-03-19.
- **Course 1:** Ray Dalio, "How The Economic Machine Works" (2013), an economics explainer, not a trading course. "Rates rising = get out" failed everywhere. "Debt growing faster than income = get out" gave QQQ 12.48% / -30.46% but trailed buy and hold in the second half and failed on the S&P (7.56% vs 9.03%). Neither beats core OR 12-month. Logged in research\courses\LIBRARY.md.

## Volatility rule on top of the core (2026-12-18): FAIL, and NQ day trading paused

- NQ day trading paused by Drew, 2026-12-18 (jobs APEX_NQF_DAILY and APEX_DREW_WEEKLY off; nothing deleted).
- 22 tests written in advance (VIX above 20 / 25 / 30 with cap at 1x, half leverage or all SGOV; QQQ 60-day movement above 20% / 25% with cap at 1x; on core 0.30 and core OR 12-month), QQQ 2000-03-08 to 2026-12-17 and the S&P 500 1990+: **0 of 22 pass.** The core's worst drop (-41.45%, July 2015 to June 2016) began with VIX at 11.95; high VIX lasts into the rebound (2020: VIX above 20 to cash saved 20.5 points down and missed 69.5 points of the rebound). Closest: VIX above 20, half leverage, on core OR 12-month: 11.83% / -32.23% vs 13.87% / -41.91%, but it cost 4.47 points a year in the second half and 3.34 on the S&P, and beat 87.2% of random shifts (needed 99.77%).
- Decision: core OR 12-month (0.30) is the main answer on the button; the plain core stays as the comparison book.

## Prop brainstorm (2026-12-19): rule A (noise-area momentum) passes on CFD data

- Tradeify 12-07 rulebook: no monthly or activation fees, news trading allowed; flat time, overnight holding and evaluation time limits are NOT in the rulebook (overnight rule D not run). NQ=F 1-minute save back on (data only).
- Edge-needed map: on Flex a lost account costs only the fee, so random trades come out about $0 per account; +$500 per account needs about +0.1 to +1 point a trade after costs at 10-40 point swings, about +10 at 160. Every R14-R23 version sits at or below break-even over 12 years. VIX>20 afternoon rule with sizing fixed (today's dollars, share of drawdown): -$152.56 per account 2020-2026, FAIL.
- Candidates, today's dollars, 2014-12-10 to 2026-12-04 (Dukascopy CFD), after costs: **A, noise-area intraday momentum (Zarattini, Aziz & Barbon 2024): +11.9 points a trade, beat 100% of random runs, both halves positive (+12,610 / +19,635 points), profit in 12 of 13 calendar years; Tradeify 50K, 50% consistency, Flex, 1 MNQ (picked on 2014-2020): +$883 per account and 43% paid in 2020-2026, median first payout after 111 trading days; random-direction trades on the same account +$2.52. PASS, but only a candidate**: CFD prices with no real volume (VWAP approximate), only 11 trades on real futures, and most of the 12 years predate the paper, so its authors saw them. B, 5-minute opening range: +5.9 points, 98.7% vs 98.75% needed, -$147 per account, FAIL. C, last half hour: -2.1 points, FAIL.
- **Drew's call (2026-12-19): no forward paper tests.** A backtest on years the rule was never tuned on, with no look-ahead, stands in for paper trading. The rule A forward test and the R23 forward test planned from 2026-12-21 are dropped; the NQ=F 1-minute save stays on as data only.
- **Why the displacement tests took so few trades:** R23 took 189 trades in 27 days (about 7 a day). The limits came from the rules written from the videos: trade only toward the fair price, no new entries after 10:30 CT, up to 5 per push. The only all-day version (unlimited layering, 61,835 trades over 12 years, about 19 a day, -0.61 points a trade) ran on the R15-R18 code that the Dec 2-4 chart audit showed was wrong. So "every displacement, all day" has never been tested with the fixed R23 candle rule. That test is next.
- **Drew's account plan (2026-12-19), checked by coin-flip simulation on the Tradeify Select 25K rules pasted 2026-12-07:**
  - Plan: eval 1 NQ, $500 risk, $750 target, 50% consistency. Funded first trade 1 NQ, $1,000 risk, $2,000 target. Then $150 1:1 trades on 3-5 MNQ until 5 winning days. Withdraw half; 90% split; about $90 an account.
  - The 37.5-point target nets $744.24 after the $5.76 commission, so two wins total $1,488.48, short of $1,500. 38 points fixes it.
  - Random trades: eval pass 28.3%; funded first trade 33.2%; 9.4% of accounts paid (1 in 10.7); average payout $879. That is -$8 an account at $90 and -$53 at $135; break-even is 10.2% paid.
  - 3 of 10 paid needs about 55% wins on both the 25/38 and 50/100 trades.
  - R23 won about 76 of 189 at 25/37.5 (40%, estimated from its total), which is the coin-flip rate.
  - Drew's real ES file (45 days) has been in every test since R20.
  - Drew's displacement skip rule: under 20 points from the fair price.
- **Round result (2026-12-19), Drew's plan on R23: FAIL, all 8 versions.**
  - Calculator check: eval pass 27.55% (the cloud's 28.3% wrongly applied the funded-only +$100 lock in the eval; corrected cloud rerun 27.61%). Coin flips come out about +$52 an account at $90 when every later payout counts.
  - Judge years 2020-12 to 2026-12 (CFD): -$21.51 to +$22.23 an account at $90, so $30-$74 worse than coin flips. Every version loses at $135. 0.6-0.9 of 10 accounts paid. All 5 same-day accounts unpaid 71-94% of the time. Best version beat 58.8% of random runs (bar 99.4%); in layers, random directions paid more. Pick years had +$229 an account in one version, which fell to -$21.51 in the judge years. Most versions lose on NQ=F (28 days) and the ES file (45 days).
  - Video trader: no dated real-money results in his transcripts, only payout claims. On the 14 days he showed trades: +388.5 points for him vs -500 for R23, from his bigger targets on winners and R23 taking about 2.5 times as many trades.
  - Rule A: +11.10 points a trade since the paper went public (May 2024; beat random 94.7% in 2.5 years). Next-bar fills +11.84 (+$868 an account, 50K). Band-only stop +12.66 (+$736). Same trades on NQ=F as on the CFD on the 3 shared days.
  - Data quotes (not bought): Databento pay per GB (exact cost shown before paying); FirstRate NQ 1-minute from 2008 about $299 (third-party listing); PortaraCQG by quote; Barchart with membership.
  - Gamma: GEX below 0 at the previous close (about 10% of days) has about twice the normal daily range, with the afternoon moving more than the morning. R23 did +0.2 to +5.5 points better on those days, found after looking.
  - Diagnosis: the direction. Betting on a return to the fair price is at or below a coin flip, while rule A, which goes with the move, beats random.
- **Round NEXT2 (2026-12-19):**
  - Diagnosis corrected: R23 entries point neither way. 38 toward before 25 against happened 39.2% of the time vs 40.6% for 38 away (2020-2026 CFD); random minutes gave 38.1% / 40.4%. 100 toward before 50 against: 28.6% (break-even 33.3%). The typical trade ran +24 in favour before the stop and -39 against before the target. The trader's 18 shared trades: his exits +87.75 points vs ours -12.5. No clear skip rule, so 2a was not run.
  - **Drew's fixed trades on rule A entries PASS the pre-set bar (CFD only):** 25K, 2020-2026, +$150.93 an account at $90 (+$105.93 at $135), 1.31 of 10 paid, beat 100% of 1,000 coin-flip runs (coin flips about +$52), and positive in the early years. But rule A gives about 0.9 signals a day, so buying 15 evals a month loses $836 a month. Buying only when fewer than 2 accounts are alive made about +$300 a month (found after looking).
  - Rule A's own exits sized to the drawdown: FAIL (25K -$89.51, 50K -$47.84, 92.3% vs 98.3%). GEX below 0: no real difference for rule A. Databento needs a key on Drew's PC.
  - **Drew's displacement, in his words (2026-12-19):** not body size; a close beyond the wicks of the last consolidation (4-6 or more bars) that breaks the last higher low (short) or lower high (long). Target 100 / stop 50. R23 (3-candle window, 60% body) is not this. The trader's last entry, 11:00 ET, is 10:00 CT, while tests ran to 10:30 CT.
- **Drew's account plan, final wording (2026-12-19):**
  - Eval 25K: 1 NQ, $500 risk / $750 target.
  - Funded day 1: 1 NQ, $1,000 risk / $2,000 target, to build the buffer.
  - Then 3 MNQ, $150 / $150, one try a day (a loss is fine), until 4 more green days.
  - Withdraw half, and keep running the account.
  - As many accounts and firms as possible: money a month = evals x average $ per eval.
- **Cloud check of the funded plans (coin flips, 25K Flex, 6 months per funded account, every payout counted):**
  - Drew's buffer plan: 33.1% reach a first payout, $527 paid out per funded account, +$55 per eval at $90.
  - 5 MNQ 50/100 to $1,900, or 1 NQ 25/50 to $1,900: about 22.5% paid, $376-$385, +$13 to +$16.
  - No buffer (3 MNQ 1:1 from day 1): 71% paid but a $117 first payout, $358 in total, +$8.
  - With +5 points of win chance, Drew's plan makes +$183 per eval, still the best.
  - Eval trade sizes at coin flips: 25/38 passes 27.4%; stop 49 / target 38 (win twice in a row) 31.9%; 5 MNQ 50/100 19.2%.
  - A $150 green day on 3 MNQ needs 26 points ($150.54 after commissions).
- **Round NEXT3 (2026-12-19):**
  - Tradeify allows group trading between accounts you own (no opposite directions). A Flex green day is $100 profit on 25K and $150 on 50K.
  - **Rule A + Drew's plan, every account taking every signal: PASS, candidate only (CFD, 2020-12 to 2026-12).** 25K, 15 evals a month, no new evals while 5 funded accounts are live:
    - 25/38 eval: +$1,153 a month at $90 (+$692 at $135), beat 1,000 of 1,000 coin-flip runs;
    - 49/38 eval: +$1,043 a month;
    - 25K at 40 a month: +$2,129; 50K at 40 a month with a second firm: +$7,448.
  - Catches: 44 of 73 months lost money; a drop of up to $18,438 (bottom 2026-09); the last 12 months lost $5,577; CFD prices only; accounts win and lose together.
  - **Structure-break rule (as written from Drew's words): FAIL.** It matched 1 of Drew's 11 KEEP marks and 4 of the trader's 31 trades, so the wording was too strict. 100 toward before 50 against: 31.6% of the trades that hit one side (break-even 33.3%).
  - Account audit and Databento not done. The files are not on the PC yet. The key goes in a Windows user environment variable that Drew sets himself, per the PC's CLAUDE.md, not in a .env file.
  - Next: Drew's layering by distance. R23 displacements 100+ points from fair go to funded accounts (50/100), under 100 go to evals (25/38); windows of the first 1.5 h vs the first 2.5 h.
- **Round NEXT4 (2026-12-19):**
  - Drew's layering by distance did not pass the gate.
    - Eval side (20-99 points from fair, 25/38): 42.0% (8:31-10:00 CT) and 40.8% (to 11:00), against break-even 39.7% (40.5% after commission) and random minutes 38.3% / 38.7%. Real NQ=F 51.5% (34 trades); the ES file 36.7% (98).
    - Funded side (100+ points, 50/100): 29.0% / 28.8%, below 33.3% and below random minutes (29.9% / 29.7%). The full test was not run.
  - Rule A plan details: the -$18,438 drop is the main setting (25K, 15 a month, work the 5 first), March 2025 to September 2026. 25K 40 a month: +$2,129 a month, -$30,938 drop; with a second firm +$3,129 / -$49,127; 50K 40 a month with a second firm +$7,448 / -$73,330. 35-45 of 73 months lost money.
  - Why 2026 lost: rule A still made +12.00 points a trade (+15.34 before) and eval pass held (21.7% vs 21.8%). The $2,000 trade (fixed 50/100) won 7 of 31 in 2026 vs 56.8% before.
  - Cloud reading:
    - NQ roughly doubled in price since 2021, so a fixed 50-point stop now sits inside normal swings. Stops and targets should scale with rule A's noise band, with MNQ count setting the dollars.
    - With an edge, many small trades beat one big one; with none, one big trade is best. Example (same 50/100 trade, 45% wins, 25K rules, 6 months): 1 NQ +$334 per eval vs 2 MNQ +$1,125; with coin flips all sizes lose about the same.
- **Round NEXT5 (2026-12-19):**
  - The rule A account tests already scaled stops to today's price. Rule A's move against the trade grew from a median of 8 points (2015) to 57 (2026), but stayed 0.37-0.62x the noise band. **The cloud's "fixed 50-point stop" explanation was wrong:** 2026 trades simply went against more often (the 2026 buffer stop was 0.37x the band, against 0.45x in 2021, when that trade won 90%).
  - **Scaled plan: FAIL.** Picked on 2014-2020: stop 0.5x band, target 2x stop, $200 risk. 2020-2026: +$1,908 a month, but it beat only 94.9% of coin flips (bar 97.5%) and lost $13,770 in 2026.
    - Boom and bust: the money came from 2018 (+$217k) and 2023 (+$116k); 6 of 12 years lost; nothing paid out since early 2025.
    - Drew's plan with the same stops: +$411 a month, 9 of 12 years up, 2026 -$4,448.
  - **R23 eval trade on unseen 2014-2020:** 44.7% of 206 trades (8:31-10:00 CT, 20-99 points from fair, 25/38), against break-even 40.5% and random minutes 35.9%. 2020-2026 was 42.0% of 1,609. Suggestive, not proof.
  - Firms, with the Part 2 plan: Topstep 50K +$638 per eval, Tradeify 50K +$575, Lucid 50K +$214 (third-party figures). Apex not run. Every firm loses in 2026, with 46-54 of 73 months losing; the firm changes the size, not the shape.
  - **Pivot (cloud reading):**
    - NQ trends. Rule A still made +12.00 points a trade in 2026, but its money comes in bursts and its trades need room, which prop rules punish.
    - Next: measure rule A as designed. Run the same rule unchanged on markets that do not move together (ES, gold, crude, 10-year note, euro) to steady it and add signals. Fit an account only after that. Test R23 as an eval-only plan on the side.
- **Round NEXT6 (2026-12-20), 1 MNQ, today's dollars, after costs, Dukascopy CFD:**
  - **Rule A as designed (own exits), NQ 2014-12 to 2026-12:** +$445 a month, up in every full year, 2026 +$5,135. Worst drop -$6,930 (2020-03-17 to 2020-06-10). Longest time without a new high 542 days (2025-04 to 2026-10). About $23,100 per MNQ to keep the worst drop at or under 30%, so about $52,000 per $1,000 a month. Real NQ=F: 11 trades (+$326).
  - **Prop, rule A as designed at 1 MNQ, 2020-12 to 2026-12: the best prop result so far.**
    - Tradeify 50K: +$1,947 a month, 100% of coin flips beaten, 2026 +$20,259.
    - Topstep 50K: +$1,657, 100%, 2026 +$22,112.
    - Topstep 100K and 150K lose overall at 1 MNQ (monthly fees, slow to reach the target).
    - Sizing so the worst drop fits the drawdown gives 0 contracts at every size.
  - Correction to NEXT3: with a hard limit of 5 funded accounts, the main result is +$877 a month (not +$1,153), and 2026 is -$2,387.
  - **R23 eval-only plan: FAIL** (-$82 per eval, 71 of 73 months losing, 0.1% of coin flips beaten). It passed only 6.9% of evals, which contradicts its 42% trade win rate, so this needs an explanation.
  - Own account: the report's "11 MNQ / $258,000 for $6,000 a month" does not match its own +$445 and $23,100 per MNQ (13.5 MNQ, about $312,000), so a check is pending.
  - Multi-market (Part 2) not run: the Dukascopy downloads are slow. Next: real CME futures from Databento (outright contracts only, one contract per day chosen from prior-day volume, no spreads, no stitching within a day), then rule A and the prop results on real prices.
- **Round NEXT7 (2026-12-20), real CME futures (Databento, GLBX.MDP3 1-minute, most-traded contract per day from prior-day volume, no spreads; about $102.75 of data, inside the free credit per Claude Code; Drew's ES file matches 100% on 60,765 shared minutes):**
  - **Rule A on real NQ is confirmed:** +$455 a month at 1 MNQ (2014-12 to 2026-12; CFD showed +$437). Worst drop -$4,831 (CFD -$6,829). 2026 +$5,695 to 12-04.
  - **More markets: FAIL.** After costs only NQ and ES make money; gold is about flat; crude, the 10-year and the euro lose (costs are 28-34% of the noise band). The 6-market portfolio: -$72,165 in 2020-2026 and -$19,996 in 2026.
  - **Prop on real NQ: FAIL against the bar (97.5%).** 3 MNQ, picked on 2014-2020, 2020-2026:
    - Tradeify 25K +$655 a month (96.8%, 2026 -$2,607);
    - Tradeify 50K +$691 (90.7%, 2026 +$10,121);
    - Topstep 50K +$1,231 (85.4%, 2026 +$12,801);
    - both 50Ks together +$1,922 a month (2026 +$22,922).
    - Last round's CFD best (+$1,947, 1 MNQ) is +$599 (85%) on real prices.
  - Own account: $6,000 a month needs about $200,000-$212,000 (worst drop at or under 30%).
  - The R23 eval-only failure was the plan, not a bug: about 2 trades a day per eval. First signal only: 25.9% pass.
  - **Cloud reading:** the edge is real but the 50K container is small for rule A's normal losing streaks at 3 MNQ, and 15 evals a month per firm can outrun 5 funded slots. Next: split luck from edge in the prop results, buy evals only to refill funded slots, size by volatility (as in the paper and the core), and look for fixed (non-trailing) drawdown accounts.
- **Round NEXT8 (2026-12-20), real NQ, picked on 2014-2020, judged 2020-12-04 to 2026-12-17, after costs, today's dollars (Drew confirmed no Databento charge):**
  - Luck vs edge: on coin flips, Tradeify's rules lose -$245 to -$738 a month, and Topstep's earn +$317 / +$491 at 2-3 MNQ. Rule A adds about $370-$1,800 a month over coin flips. Funded accounts almost always end at the drawdown, after 12-47 trading days. At 15 evals a month, 82 passed accounts never got a funded slot.
  - **Fix: buy an eval only when funded + evals running < 5 + N (N = 3 picked), base 3 MNQ with volatility sizing 0.5x-2x.**
    - Topstep 50K: +$2,332 a month, 98.7% of coin flips, 2026 +$27,838, worst drop -$6,157. PASS.
    - Tradeify 50K: +$1,395, 97.6%, 2026 +$28,148, worst drop -$21,066. PASS, just.
    - Vest 50K (drawdown fixed; each profit claim restores the $3,000 cushion): +$3,203, 99.9%, 2026 +$43,698, worst drop -$37,773. PASS with big doubts: NQ prices stand in for its Nasdaq-100 index product, its spread is not published, and the claim level was assumed.
    - Buying fewer evals did most of the work. Both picks sat at the largest setting allowed.
    - Volatility sizing does worse in an own account (+$667 vs +$926 a month at base 2), so keep fixed size there.
    - Elite Trader Funding static 50K lost in 2014-2020; Phidias' static $650 is too small.
  - **Adding ES: no.** Both lose on the same day 39.8% of the time (about 28% if they moved independently). In an own account it adds +$107 a month but deepens the worst drop to -$8,343.
  - **Cloud reading:** about 10 prop versions of rule A have now been tried, so 98.7% is strong but not airtight. It is credible because rule A is proven on real futures and the fix removes a plain waste rather than tweaking the signal. Next: stress tests (+1/+2 points, 1 minute late, list prices), the official rule checks (copy trading, scaling, Vest for US residents), then a TradingView chart tool checked trade by trade against the engine.
  - **Cloud rule check (2026-12-20, from web search of the firms' help pages; the cloud could not open the pages, so the next round must confirm the official text):**
    - **Topstep:** a call-up to a Live Funded Account closes all open Express Funded Accounts, and only one Live account is allowed. Its FAQ says a trader can decline. From 2026-12-17 the call-up offers a choice between the Live account and a payout instead.
    - **Topstep payouts:** 5 winning days of $150+, then up to 50% of the balance. The cap per payout on 50K is $2,000 on one official page and $5,000 on another. The Maximum Loss Limit resets to $0 after a payout. Price for 50K: $49 a month plus $149 activation, or $95 a month with no activation fee (since 2026-04-28).
    - **Tradeify:** moving a trader to live closes all Sim Funded and evaluation accounts. Only funded accounts with at least 1 payout move to Elite Live. Tradeify reviews after 4 payouts from one account, and the move is automatic at $80,000 in total payouts.
    - **Vest:** sources conflict on US residents. One report says Vest's General Terms (2026-10-06) list the United States as prohibited.
    - **Meaning:** the NEXT8 model runs 5 funded accounts for 6 years with no move to live, so +$2,332 and +$1,395 a month are best cases. The next round models the full cycle: churn until the move, then the live account or a decline, then start over or rotate firms. Every decision uses the worst timing for the move.
- **Round NEXT9 (2026-12-20), the firms' official rules, real NQ, judged 2020-12-04 to 2026-12-17:**
  - **Rules confirmed on the firms' own pages:**
    - Topstep: a call-up closes all Express accounts, and only one Live account is allowed. From 2026-12-17 the trader chooses Live or a final payout. The drawdown resets to $0 after a payout. The 50K payout cap is $2,000 ($5,000 is the 150K cap). At most 5 new Combines a month.
    - Tradeify: the consistency rule is 40%. Its guides put the move to live at 10 payouts in total, or 3 from one account, at Tradeify's choice.
    - Vest: dropped, because no official sentence about US residents could be found.
  - **Effect of the official rules (worst call-up case):**
    - Topstep 50K at fixed 3 MNQ: +$280 a month (NEXT8 showed +$2,273). With the official rules but no move to live: +$1,212.
    - Tradeify: -$1,094 a month, so dropped. Its live rules are not published, so live was counted as $0.
  - **Stress (+1 point and 1 minute late):**
    - Fixed 3 MNQ: +$587 a month, 2026 +$13,048. Passes the keeper rule.
    - Volatility sizing: +$287 a month, 2026 -$2,877. Fails.
    - Worse fills showing more money means the prop result is mostly the timing of blow-ups and call-ups.
  - **Payback and drops:**
    - 27% of start months were ahead after 6 months (median -$1,991), and 51% after 12 months.
    - Worst drop -$18,016 (2023-07 to 2026-03), with 41 months without a new high. 2024 and 2025 paid nothing.
    - Skipping 20% of entries: median +$394 a month. A resting safety stop lost money in every version.
  - **$6,000 a month:**
    - The 2014-2020 pick (7 Topstep-like firms at 5 MNQ) lost -$858 a month on 2020-2026. Worst drop -$139,132; it beat only 38.5% of coin flips.
    - Own account: about 18 MNQ for +$6,930 a month, with a worst drop near -$105,000. Keeping that drop to 30% takes about $350,000.
  - **Alert tool built:** a Pine script that only draws and alerts, plus a trade-by-trade comparison script. The engine shows 13 trades and +1,561.75 points for 2026-11-18 to 2026-12-17. In 2026: 1.74 alerts a day (max 8), and no action on 42% of days. TradingView cannot send orders to Topstep; the TopstepX Trade Copier does that.
  - **Count:** 50 prop versions have been judged on 2020-2026.
  - **Cloud reading:**
    - Per dollar that could be lost, the own account beats the Topstep plan. Own account at 3 MNQ under stress: about +$1,155 a month for a worst drop of about -$17,500. Topstep: +$280 to +$587 for -$18,016.
    - Two things to check before parking prop: the zero payouts in 2024-2025 (rule A made money in both years), and the call-up's final-payout option (as a fixed policy, with no hindsight).
    - Next: judge with a block bootstrap instead of one historical path; build the own-account plan, including rule A stacked on the core; find the cheapest alert setup.
- **Round NEXT10 (2026-12-20): prop parked, own account and core + rule A measured:**
  - **"2024 and 2025 paid nothing" is not a bug.** Every account takes the same trades, so they pass together and blow together. At 3 MNQ one normal losing trade costs $600-$1,800, and the median Express account lasted 7 trading days.
    - Rule A (own account, 3 MNQ, stress) made +$4,302 in 2024.
    - All of 2025's +$7,135 came from 2025-04-09 (+$13,116); without that day 2025 was -$5,981.
  - **Topstep call-up choices:**
    - The final payout is "a percentage of your eligible LFA starting balance". The percentage is not published, so 10% was used for decisions.
    - "Always Live" was picked on 2014-2020 (+$355 vs +$233 a month).
    - Being called up costs money under every policy.
  - **Bootstrap, 1,000 replayed histories of 2020-2026 days:**

    | | Avg a month | Ahead after 6 months | Median drop |
    |---|---|---|---|
    | Topstep 50K plan | +$407 | 25% | -$10,799 |
    | Coin flips | -$1 | 18% | -$15,080 |
    | Own account, 1 MNQ | +$378 | 80% | -$4,249 |

    The prop keeper rule fails, so prop is parked.
  - **Own account per MNQ (stress):** +$367 a month (2014-2026), +$385 (2020-2026), +$600 (2026). Worst drop -$5,864 from 2025-04-25 to 2026-01-30, with a new high on 2026-10-16 (about 18 months under water).
  - **Core + rule A at 0.5 MNQ per $20,000:** 31.4% a year vs 17.2% for the core alone (2020-2026). Worst drop -30.2% vs -34.1%; rule A tends to earn in the core's bad months. Caveats: fractional contracts adjusted daily, and the size was a fallback pick (no mix met the 30% limit on 2014-2020; the core alone dropped 36%).
  - **$6,000 a month:** about 16 MNQ, needing about $313,000 for a 30% past-worst drop. Reinvesting: from $200K, about half the histories get there within 24 months; from $100K, 6% within 36 months; from $50K or less, none.
  - **Alert tool:** a 30-minute Pine script that works on TradingView Essential ($12.95 a month, billed annually). Live alerts with CME real-time data cost $19.95 a month; the TopstepX/ProjectX API is $14.50 a month. Broker commissions on micros: NinjaTrader/Tradovate $0.39 per side plus clearing; Optimus $0.25 per side.
  - **Count:** 51 prop versions judged on 2020-2026 (56 counting every policy row).
  - **Cloud reading on regimes (Drew asked whether separating regimes, years, the 200-day, VIX or gamma would help):**
    - Rule A already scales its band to the last 14 days of swings. Compare years in band units (points divided by the band width at entry), not points.
    - Profits sit in a few huge days, so regime buckets mostly measure luck unless they count episodes, drop the top 3 days, and hold in both halves under a bar set in advance.
    - Earlier evidence: GEX below 0 made no real difference to rule A (NEXT2, the sign flipped between halves), and 0 of 22 VIX or volatility overlays passed on the core.
    - The most useful untested split is before vs after the paper went public (May 2024).
    - A regime may justify a small size tilt (never off), but it cannot fix the capital math: a 20% better edge only cuts $313K to about $260K.
- **Round NEXT11 (2026-12-21): does rule A's edge change with the market? (per MNQ, stress)**
  - **Edge per unit of swing is flat 2014-2026.** Each trade is measured in band units (points divided by that day's noise band). Dollars grew only because the average band went from 17 points in 2015 to 109 in 2025.
  - **Since the paper (May 2024):** +0.057 band units a trade after vs +0.083 before. A gap that size appears by chance 38% of the time. The range for "after" is -0.049 to +0.152. Without its 3 best days, "after" is +0.007.
  - **No regime passed the bar set in advance.**
    - Closest was VIX under 20 vs 20 and over (better in both halves and without the top days, but it beat only 85.5% of random splits; 99% was needed).
    - GEX on real NQ: no real difference.
    - Trend: no published reason.
    - Jobs-report vs FOMC days: spotted after looking, so not acted on.
  - **What to expect:**
    - Months starting with VIX under 15: +$250 a month, 41% losing months. VIX 20-30: +$602, 35% losing.
    - 2024 (calm): +$120 a month, 5 of 12 months losing. 2022 (wild): +$628, 3 of 12 losing.
    - Losing runs of 4 months happen. Calm 2017 and 2019 came right before 2018 and 2020.
  - **Core + rule A with whole contracts (0.5 MNQ per $20,000, rounded down, reset monthly), 2020-12 to 2026-12:** 29.4%-31.5% a year with a worst drop of about -30%, vs 17.2% and -34.1% for the core alone. Keep at least 1 MNQ: at $40K, rounding down to 0 MNQ cost rule A's 2026 (-1.2% vs +22.9%).
  - **Alert check plan:**
    - Run 10 trading days with alerts on and no trades.
    - Without the $7 CME add-on the alerts come about 10 minutes late, with the same decisions.
    - Engine data costs about $0.17 at Databento.
    - Not yet confirmed: whether TradingView Essential can export the trade list to CSV.
  - **Counts:** own-account versions 3, prop versions 51. Nothing new was judged.
  - **Cloud reading:**
    - The "fading" check is not fair as run. Cutting 3 days from 2.6 years removes far more than cutting 3 days from 9.4 years. Remove the same share of best days from each side.
    - The research phase is essentially done. What remains before a real-money decision: verify the alert tool on past days, run the 10-day live alert check, choose one broker for both strategies, write a quit rule now (false alarms vs speed), and check how the engine and the Pine script handle early-close days.
- **Round NEXT12 (2026-12-21): getting ready to run core + rule A (paper only):**
  - **Not fading (fair cut):** remove the same share of best days from each side. Top 0.5% removed: +0.029 before vs +0.007 after, in band units per trade; a gap that size appears by chance 34% of the time. With the top 1% removed, both sides go below zero. Rule A has always depended on a few big days: the median trade loses in every year 2015-2026, and only 39% of trades win.
  - **Quit rule (fixed now):** after each trade, score = max(0, score + 0.0386 - that trade's band units). Stop rule A (keep the core) at 39. The score was 6.2 on 2026-12-17.
    - It fired once on 2014-2026 (2016-09-08), about 0.7 false alarms per 10 years.
    - If the edge dies, the median time to catch it is 27 months (90% within 62).
  - **Plan numbers, $100K, at least 1 MNQ:** core + rule A 30.8% a year, worst drop -33.0% (2015-07 to 2016-06), 2014-12 to 2026-12. Core alone: 17.4% and -36.3%. 2020-2026: 30.4% and -30.1%.
    - The longest time under water was 645 days, and 89% of 12-month windows ended ahead.
    - Per $10,000 of account: about +$255 a month, with a past worst drop of about -$3,500.
  - **Broker:** tastytrade confirmed (MNQ $0.75 a side plus $0.30 clearing plus exchange and NFA fees; ETFs $0; one margin account; TradingView orders). Interactive Brokers, TradeStation and Schwab were not confirmed (blocked pages).
  - **Early closes:** handled correctly by the engine and the Pine script. Rule A skips early-close days and the next day.
    - Trading those next days would have added +$2,538 per MNQ over 12 years, almost all on 2018-12-26.
    - Flag: 4 ordinary full days were dropped (2014-12-26, 2015-01-02, 2025-12-26, 2026-01-02).
  - **Alert prep:** TradingView Essential can export the List of trades. Review zip NEXT12_REVIEW.zip (38 files, no keys or private files).
  - **Cloud reading:**
    - Rule A is finished as research. Left: the chart checks (Drew has the free TradingView plan with real-time NQ through Tradovate), the 10-day live check, the cloud code check of the zip, and two small fixes.
    - The two fixes: explain or fix the 4 dropped days, and trade the day after an early close, since it is a normal full session (as own-account version 4).
    - Prop firms remain a poor fit: rule A wins rarely but big, and prop rules punish that shape.
  - **Next phase (Drew's request): stocks on daily and weekly charts.** The bar is the whole plan: a new idea must raise core + rule A's return at the same or smaller worst drop.
    - Pre-set tests: weekly vs daily trend filter; point-in-time NASDAQ-100 momentum and 52-week-high selection instead of a hindsight "Mag 7"; index additions (published work says the effect has mostly disappeared since 2010); what to hold when the core is out (TLT, GLD or T-bills by 12-month return); correlation regimes as information only.
    - Warning: searching many stock pairs for lead-lag patterns guarantees false hits.
- **Round NEXT13 (2026-12-21): rule A on the chart, two fixes, stock phase round 1 (per MNQ, stress):**
  - **Chart:**
    - The 30-minute script runs as a backtest on TradingView's free plan: 5,000 bars is about 108 trading days. It shows the bands, VWAP, arrows, an "act now" bar and a stats table.
    - With no 1-minute history, VWAP comes from 30-minute bars. That gives 97.4% identical trades over 2014-2026 and the same money; all 13 trades in the 20-day window match.
    - The free plan has no active technical alerts and no trade export, so the trades are copied by hand.
    - Not yet run on TradingView itself. Real-time NQ through Drew's Tradovate link is unconfirmed.
    - Eval at 1 MNQ in 2026: worst closed day -$728, worst point inside a day -$905, worst 10-day stretch -$1,751.
  - **Fixes (own-account version 4):**
    - The 4 dropped days were mistakes (a guard dropped every Friday Dec 26 and Jan 2) and are restored.
    - The day after an early close now trades, using the early-close day's last price as the previous close.
    - Results: 2014-2026 +$390 a month (v3 +$373); 2020-2026 +$389 (v3 +$393); 2026 +$606 (v3 +$627). Worst drop -$6,341 (v3 -$5,864).
    - The new days made +$2,324, and 2018-12-26 alone made +$2,437.
  - **Quit rule re-run on v4 (same method):** stop at 40, add 0.0399 a trade, score 9.1 now. It fired once in the past, on 2026-01-29, after which rule A made +$8,763 per MNQ through 12-17. The old 39 / 0.0386 setting would have fired twice on v4.
  - **Stock phase round 1:** the plan to beat (v4) is 31.5% a year with a worst drop of -33.1% (2014-12 to 2026-12, $100K). All 4 tests failed, so 4 stock versions are now judged.
    - T1, 40-week trend: whole plan 31.3% vs 31.5%.
    - T2a, 5 momentum stocks: 21.5% vs 17.1% a year but a -57% drop vs -29%, and it beat only 75% of random picks. About 24 members a month have no free data, which flatters it.
    - T2b, 5 stocks nearest their 52-week high: 9.8% vs 17.1%.
    - T4, TLT/GLD when out: plan 33.8% vs 34.6%, drop -32.5% vs -30.0%.
    - T3, index additions: no drift after the add (0.6%-0.9% behind the index a month later). A +1% to +2% run-up before it shows only as a 5-day stand-in, since the free lists lack announcement dates.
    - T5, correlation (info): a high correlation among the biggest Nasdaq stocks was followed by QQQ +7.2% vs +2.8% over 3 months, but the cut-offs used the whole history.
  - **Cloud reading:**
    - Use v4's re-run quit rule: it is the same method on corrected trades, not a choice made to dodge an alarm.
    - A stop rule that fires at the bottom of a drawdown (2016, 2026) needs a written pause-and-resume step. Pause, keep scoring automatically, and resume when the score falls below 20.
    - The plan's worst drop (2015-07 to 2016-06) comes from the core running near 2x in calm markets before shocks. Test a risk budget between the core dial and the rule A size, picked on 2014-2020 and judged on 2020-2026.
    - Run T5 once with past-only cut-offs as a when-out rule, and check whether it is just VIX in disguise.
    - Drop the momentum sleeve (failed the random test) and the add run-up (no free announcement dates, tiny effect). The stock phase stops if T5 fails.
- **Cloud check (2026-12-21): Drew's first TradingView run, and the NEXT14 update:**
  - **The screenshots are not rule A's market.** The script ran on the S&P 500 cash index (SPX, 30 minutes), not NQ, and the data was delayed: an orange D, and the bar timer showed 20:30 left at 10:19 CT, so the chart ran about 10 minutes behind.
    - The shape looked like rule A: many quick stops, and all-day winners on Dec 10, 17 and 18. But nothing on it can be compared with the NQ engine.
    - The second screenshot's empty middle was the price scale, not missing trades.
    - An IV Rank panel was also on. It is not part of the rule.
  - **Precision vs success:**
    - Precision is the trade-by-trade match on NQ. The chart's math matched 97.4% of trades over 2014-2026 and 13 of 13 in 2026-11-18 to 2026-12-17, checked by computer; the chart itself is still unchecked.
    - Success comes from the 12-year test (+$390 a month per MNQ at stress), not from weeks of chart. About 4 in 10 months lose, so live results alone need years to prove the edge (rough estimate 27-77 months, about 43 at 38% losing months).
  - **Drew's stock-phase ideas vs the record:** volume-expansion breakouts (F23, 0 of 24), weekly trend (T1), rate of change (the 12-month rule, kept), volatility regimes (0 of 22), momentum stocks (T2a), 52-week highs (T2b), index additions (T3), bonds or gold when out (T4), calendar, overnight and pre-FOMC (failed), rule A on ES (NEXT7, deeper drop).
  - **New in NEXT14:**
    - A chart check kit for NQ, the cost of acting 2-15 minutes late, and a "what normal looks like" table.
    - The calm-market fix (own-account version 5): in calmer-than-normal markets the core assumes only half the calm. It targets the worst drop, which began with VIX at 11.95; all 22 failed volatility rules cut size only when markets were already wild.
    - B5 re-tested in the margin account (version 6). It was set aside only because a cash account had no spare cash when it fired.
    - Both are judged inside a 36-setting risk-budget grid, picked on 2014-2020 and judged on 2020-2026.
    - T5's bar is raised to 99%, since it is the 5th stock version.
  - **Counts:** own-account 4 (versions 5 and 6 pending), stock 4 (T5 pending), prop 51.
- **Round NEXT14 (2026-12-21): chart kit, cost of being late, quit rule, risk budget, T5 (per MNQ, stress):**
  - **Chart check kit:**
    - 14 trades from 2026-11-18 to 12-18, +1,731 points before costs. The chart version (VWAP from 30-minute bars) and the engine agree on all 14.
    - The engine rolled to NQH2027 on 12-16. On 12-15 March closed 266.25 points above December.
    - Rule A loses in 40% of months and wins 39% of trades. About 39 months of live results would be needed to prove its average.
  - **Being late:** acting 10 minutes late (as on a delayed chart) made +$409 a month vs +$390 at 1 minute late (2014-2026). The differences are within noise: being late is harmless, not helpful.
  - **Quit rule (final):** add 0.0399 a trade; at 40, pause rule A (the core continues) but keep scoring its signals; resume below 20.
    - In 2026 it would have paused rule A from 01-29 to 10-16 and skipped +$6,085 per MNQ, about $42 a month over 12 years.
    - A backup scorer on free Yahoo minutes matched 8 of the engine's 10 December trades.
  - **Risk budget, 36 settings, picked on 2014-12 to 2020-12, judged on 2020-12 to 2026-12:**
    - Plain pick: core dial 0.20 with rule A at 1 MNQ per $20,000. Judge years 41.1% a year, worst drop -19.9%; 2014-2026 41.8% and -28.5%.
    - Calm fix (version 5): 44.3% / -23.3%, FAIL (deeper drop). It helped in 5 of 9 same-size settings.
    - B5 in margin (version 6): 28.9% / -21.9%, FAIL. Both together: 46.0% / -24.1%, FAIL.
    - The plain pick sits at the grid's corner.
  - **T5: FAIL** in both halves.
    - Correlation was high on 93% of core-out days, so the test could not separate anything. That was a flaw in the cloud's test design.
    - 77% of its days were also high-VIX days.
    - The stock phase stops: 5 stock versions, all failed.
  - **Counts:** own-account 6, portfolio settings 36, stock 5 (closed), prop 51 (parked). Review zip NEXT14_REVIEW.zip: 45 files, checked clean.
  - **Cloud reading:**
    - **Do not adopt the pick yet.** "MNQ per $20,000" ties rule A's real size to the NQ price: 1 MNQ per $20,000 equals (NQ / 10,000) times the account. That is 0.42x at NQ 4,200 (2015-01), 1.24x at 12,400 (2020-12-03), about 1.84x on average over the judge years, and about 2.66x at 26,600 (2026-12).
    - **Why the corner won:** the pick years saw a fraction of today's rule A risk.
    - **Today's risk:** at today's prices, rule A alone repeating its worst drop (-$6,341 per MNQ) costs about -32% of the account before the core moves.
    - **What the drop figures measure:** the 2014-2026 -28.5% mostly measures 2015-2016 with a small rule A. The judge years' -19.9% had rule A at about 70% of today's size and relied on the core rising while rule A fell.
    - **Fix:** size rule A by risk (the noise-band width), anchored to today's band, then re-pick on a wider grid with a stress test that lines up both pieces' worst stretches.
    - **Roll days:** a prior-day volume rule normally switches around the second Thursday of the expiry month (12-10), not 12-16. On a roll day, the band's previous close must come from the new contract, or the band is off by the roll gap (266 points this time).
    - **Quit score:** it cannot still be 9.1 after the 12-18 winner (+169 points). The exact current value is needed for the chart check.
    - **Real-time data:** being 10 minutes late costs nothing measurable, so the free delayed chart is usable and real-time data is optional.
    - **Quit rule and calm fix:** keep the quit rule as written (one false alarm in 12 years is its price; no re-tuning on that one event). Accept the calm-fix FAIL without a retest.
- **Round NEXT15 (2026-12-21): rule A at real prices and real costs:**
  - **Big finding:** every earlier round, NEXT14 included, valued old rule A trades at today's NQ price, which also put costs at today's small share of the band.
    - At real prices and real MNQ costs, rule A lost money in 2014-2017 and 2019.
    - With 13-15 point bands in 2015-2017, the $4.82 cost a trade ate 0.17-0.20 band units, vs about 0.02 at today's ~200-point bands.
    - MNQ only launched in May 2019, so those years are hypothetical for micros.
  - **Size multiples** (1 MNQ per $20,000 = NQ / 10,000 times the account): 0.42x (2015-01), 1.25x (2020-12-03), 0.65x on average 2014-2020, 1.84x on average 2020-2026, 2.81x (2026-12-18).
  - **Rule A's worst losing stretch:** -34.7 band units (2025-05 to 2026-01). At today's band width that would cost 71%-96% of the account at 1 MNQ per $20,000, and 36%-48% at 0.5 (depending on the band measure).
  - **Risk-sized rule A, 25 settings, real costs:**
    - The pre-set pick is core dial 0.10 with rule A at 0.69% of the account per band unit (0.25 MNQ per $20,000 today).
    - Results: judge years +13.9% a year, worst drop -13.3%; 2026 +6.4%; 2014-2026 +11.2% and -27.2%.
    - It sits at the grid's corner, and it was the only setting within the 30% limit in the pick years, because of the 2015-2017 costs.
  - **Common-sense version (info only; every year's costs at today's share of the band):** core dial 0.20 with rule A at 0.5 MNQ per $20,000 today. Judge years +28.9% / -24.3%; 2014-2026 +36.7% / -28.4%.
  - **Stress** (rule A's worst 12 months, 2025-05 to 2026-05, together with the core's worst 12 months): new pick -28%, common-sense version -52%, today's plan -55%, NEXT14 pick -82%.
  - **Money for $6,000 a month (compounding month):** new pick about $675,000; common-sense version about $227,000. NEXT14's $187,000 used the average monthly gain; the compounding month gives $203,000.
  - **Roll days:**
    - The engine follows Databento's volume-front contract. March first out-traded December on 12-14, and the engine switched on 12-16, the usual 2-day lag (the median of 52 rolls).
    - All 51 traded roll days used the new contract's own previous close.
    - TradingView's NQ1! uses the old contract's close on its own switch day, so the rulebook now says to run the script on the dated contract.
  - **Quit score:** 8.4 after the 12-18 winner (+0.69 band units). The chart table should show 8.3 (no delay, $2.82 cost). Rule A is active.
  - **Also:**
    - A delayed-chart reminder (checks at 9:10 to 14:40 CT).
    - The leak scanner reads the address from a user variable.
    - Review zip NEXT15_REVIEW.zip: 40 files, clean.
    - Nothing switched or bought.
  - **Cloud reading:**
    - **Correction to the cloud's NEXT14 review:** it assumed the old dollar numbers used real prices; they used today's prices. The conclusion (do not adopt the NEXT14 pick) still holds, for a better reason: rule A's worst stretch at today's bands, and the -82% stress.
    - **Judge sizes on today's cost share.** The 2014-2019 losses come mostly from costs when bands were tiny. That cannot return unless NQ falls about 80% in a calm market, and it is what pushed the pre-set pick into the corner.
    - **Rule A's edge is real but rough.** Its worst stretch equals roughly 2-4 years of its average gain. Its value is in the mix, since it tends to earn when the core struggles. The worst-with-worst stress removes that help, so it is the pessimistic end.
    - **Next: one clean menu** of 8 settings, with one cost rule and risk-sized rule A. For each: the historical drop, the drop if the helpful timing disappears (random alignment), the stress, and the money for $6,000 a month. Drew then picks the size. No new strategy research.
    - **Planning number:** for the middle size, plan on about 20% a year (about $392,000 for $6,000 a month), not 30%+. 2014-2026 was unusually strong for the Nasdaq, and rule A's edge has been weaker since publication (+0.057 vs +0.083 band units a trade).
    - **Data check:** on 12-10 March traded only 1.4% of December's volume, which is unusually low 6 trading days before expiry. Confirm those minutes are full downloads.
- **Round NEXT16 (2026-12-22): one clean size menu:**
  - **Setup:** every row charges rule A's costs at today's share of the band in every year, runs the quit rule, starts at $100,000 and uses stress fills. "2014-26" is 2014-12-10 to 2026-12-17; "2020-26" is 2020-12-04 to 2026-12-17.
  - **Menu** (worst drop = in history; timing = median / worst 10% of 1,000 random shifts of rule A against the core; stress = rule A's worst 12 months on top of the core's worst 12; $6K = money needed for $6,000 a month):

| Row | Setting | 2014-26 | 2020-26 | 2026 | Worst drop | Timing | Stress | 12-month windows ahead | $6K | Within 30% on all three |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Core 0.30 only | 17.41% | 17.21% | 2.29% | -36.3% (2020-02..03) | -36.3 / -36.3 | -25.8% | 74% | $445,714 | no |
| 2 | Core 0.20 only | 14.09% | 14.40% | 9.25% | -29.6% (2020-02..03) | -29.6 / -29.6 | -21.8% | 75% | $543,295 | **yes** |
| 3 | Core 0.10 + rule A 0.69% | 18.64% | 15.39% | 6.36% | -13.7% (2025-10..2026-03) | -19.4 / -22.6 | -28.2% | 95% | $418,153 | **yes** |
| 4 | Core 0.20 + rule A 0.35% | 19.68% | 17.79% | 10.23% | -25.6% (2015-07..2016-07) | -29.6 / -30.5 | -29.4% | 83% | $397,724 | no (by 0.5) |
| 5 | Core 0.20 + rule A 0.69% | 25.36% | 21.51% | 9.94% | -25.7% (2015-07..2016-07) | -29.9 / -32.7 | -37.0% | 90% | $315,539 | no |
| 6 | Core 0.20 + rule A 1.38% | 36.74% | 28.93% | 10.31% | -28.4% (2015-12..2016-06) | -34.0 / -41.0 | -52.2% | 92% | $227,106 | no |
| 7 | Core 0.30 + rule A 0.69% | 29.29% | 24.89% | 3.49% | -31.0% (2015-07..2016-07) | -36.6 / -38.8 | -40.2% | 86% | $277,283 | no |
| 8 | Today's plan (0.30 + 0.5 MNQ per $20,000) | 22.24% | 22.68% | 4.46% | -34.2% (2020-02..03) | -36.3 / -37.3 | -54.6% | 81% | $355,493 | no (fails all three) |

  - **Rule A details:**
    - Rule A's worst stretch (-34.7 band units) costs 12.0% of the account in row 4, 23.9% in rows 3, 5 and 7, and 47.9% in rows 6 and 8.
    - The smallest account where 1 MNQ is not oversized: $80,000 for rows 3, 5 and 7, $160,000 for row 4, and $40,000 for rows 6 and 8.
  - **History drops were lucky:** in the rule A rows, the history drop was smaller than in 94-100% of the 1,000 timing shifts. Row 3's beat all 1,000.
  - **Info only, at real 2015-2017 costs:** row 3 is 11.20% / -27.2%, and row 6 is 20.28% / -53.3%.
  - **Consistency checks:** row 6 equals NEXT15's common-sense version, and row 1 equals the core at 0.30.
  - **Small checks:**
    - No partial downloads. The minute file holds only the front contract by design. Databento's daily bars equal the stored minutes on all 329 days checked. Since 2023-09 the back month trades 1.3-4.8% of the front at that point (5-8% in 2020-2023).
    - **Pine file:** load `rule_a_tradingview_30m.pine` (14,967 bytes, saved 2026-12-21, with the "Rule A status" row). `rule_a_tradingview.pine` is retired.
    - **March 2027 roll:**
      - NQH2027 expires 2027-03-19.
      - June is expected to out-trade March on 2027-03-15, as it did on the Monday of expiry week in 7 of the last 8 rolls.
      - Before the open on 2027-03-17, switch the chart to NQM2027 and restart the chart's quit-score count that day.
    - The private sizing file was updated (not quoted). NEXT16_REVIEW.zip has 16 files and is clean.
    - Nothing was switched or bought.
  - **Cloud reading:**
    - **Math checked:**
      - The $6K column matches the compounding month in all 8 rows (within $100).
      - The worst-stretch column = 34.7 x R.
      - The smallest account = $2 x 277 points / R.
      - Rule A adds about 16 points a year per 1% of risk in rows 4, 5 and 6 alike, so the menu is internally consistent.
    - **Recommendation: row 3,** with two conditions; otherwise row 2.
      - The account is at least about $80,000. Below that, 1 MNQ is oversized.
      - Drew can watch every half-hour check on the days he trades rule A. Skip whole days otherwise, and never leave a trade unwatched.
    - **Row 3 vs row 2:**
      - Higher return: 18.64% vs 14.09% in 2014-26, and 15.39% vs 14.40% in 2020-26.
      - Smaller bad-case drop: -22.6% vs -29.6% at the timing test's worst 10%.
      - Steadier: 95% vs 75% of 12-month windows ended ahead.
      - Row 2 is simpler and has no futures.
    - **Today's plan must go:** row 8 fails all three tests.
    - **Row 2 is not proven over a long history:**
      - Its -29.6% sits right at the limit, and it covers only 2014-2026 with near-close fills.
      - The record's 2000-03-08 to 2026-12-17 test of core OR 12-month at 0.30 (next-day fills) had a -41.91% worst drop.
      - So the core needs a 2000-2026 check at dials 0.10 and 0.20 before row 2 is relied on.
    - **Planning numbers for row 3 (cloud estimate, not data):**
      - About 12-13% a year. That assumes rule A at its after-publication edge (about +0.057 band units a trade, about 6.4% a year at 0.69%) plus the core part at its long-run level.
      - That is about $950-1,020 a month per $100,000 on average, so $6,000 a month needs about $590,000-630,000. History says 15.4-18.6%.
      - A $100,000 account trades 1 MNQ, an effective 0.55% at today's band, so it runs a little under full size.
    - **2026:** row 3 made only +6.36% in 2026 alone. Rule A's worst stretch and the quit-rule pause (2026-01-29 to 10-16) both fell in it.
    - **Next (NEXT17):**
      - Lock in row 3 (or row 2) in the rulebook and paper books, and add the skip-the-day rule.
      - Year-by-year, month and 6-month expectations.
      - Row 3 at the after-publication edge.
      - The core's 2000-2026 check at dials 0.10 and 0.20 with both fill methods.
      - A one-page run sheet and a roll-day reminder.
- **Round NEXT17 (2026-12-22): lock-in, what to expect, long-history core check:**
  - **Switch:** row 2 (core OR 12-month at dial 0.20, rule A off) is in force from 2026-12-23, chosen by the private size check. Row 3 stays written in the rulebook and starts on the first trading day of a month when its size rule gives at least 1 MNQ. New paper book EITHER20 from the 12-23 close; the 0.30 core and its job are kept as reference only. The rulebook has an in-force section, the size rule with its fallback, the skip-the-day rule and roll days through 2027. Reminders: a ROLL DAY popup at 8:00 CT on roll days (first 2027-03-17); half-hour popups are off while rule A is off.
  - **Skip-the-day test** (row 3, 2014-12 to 2026-12, 200 draws, medians): none skipped 18.64% / -13.7%; 20% skipped 16.65% / -14.5%; 40% skipped 14.69% / -15.3%.
  - **Expectations, 2015-01 to 2026-12** (row 2 / row 3 / core 0.10 alone):
    - Losing years: 3 of 12 / 3 of 12 / 4 of 12.
    - Average month: +1.28% / +1.52% / +0.72%.
    - Losing months: 36% / 29% / 33%.
    - Worst month: -15.5% (2015-08) / -9.7% / -7.4%.
    - Longest below a past high: 19.8 months (2015-07 to 2017-03) / 13.6 / 18.4.
    - 6-month windows ahead: 73% / 87% / 74%. Worst 6-month window: -22.7% / -12.8% / -12.1%.
    - Row 2 in 2020-12 to 2026-12: +1.24% a month, 38% losing months; every year had a dip of 9-30%.
    - Row 3 in 2018: +46% while its core lost 1.4%.
  - **Rule A since its paper (2024-05-01):** +0.057 band units a trade, vs +0.086 before. At that edge, row 3 is 13.1% a year (2014-26) and 12.0% (2020-26), with a -19.1% worst drop. Row 2 is unchanged (14.1%, -29.6%).
  - **Long-history core (core OR 12-month alone, real QQQ, 2000-03-08 to 2026-12-17):**
    - Dial 0.20: 10.18% / -31.2% (2015-07 to 2016-06) with close fills; 11.00% / -29.6% (2020-02 to 03) with next-day fills.
    - Dial 0.10: 6.49% / -17.4% (close fills); 6.85% / -18.2% (next-day fills).
    - Row 2 sits on the 30% line. The 2000-2002 crash was not its worst, because the trend rule was out for most of it.
    - Flag: next-day fills beat close fills at both dials.
  - **Admin:** NEXT17_REVIEW.zip has 21 files, scanned clean. Nothing bought or traded.
  - **Cloud reading:**
    - **Checks pass:**
      - Skipping 20% / 40% of days cost 1.99 / 3.95 points, in line with rule A adding about 10 points a year.
      - Row 2's +1.28% average month vs its 1.105% compounding month implies monthly swings of about 6% (row 3: about 4%).
      - The cloud's planning estimate for row 3 (12-13%) matches the after-paper result.
    - **Fill flag:** plausible, since daily index moves have tended to partly reverse since 2000. It contradicts the 2006+ finding for the plain core at 0.15 (one day later cost 0.45 points a year and 6.31 points of drop), so treat the two fills as a range. Row 2's worst so far is about 30-31%.
    - **Row 2 planning:**
      - About 10-11% a year over 2000-2026, vs 14.1% in 2014-2026.
      - That is about $81-110 a month per $10,000 at the compounding rate.
      - $6,000 a month needs about $540,000-740,000.
    - **Monthly row switch:** row 3 in months when 1 MNQ fits, else row 2. It moves the core dial between 0.10 and 0.20 with the band width, which makes it an untested volatility switch. Replace it with a one-way rule.
    - **Drew's question (can signals manage the worst drop; regimes; dynamic markets):**
      - More than 100 regime and warning signals were tested: 22 VIX/volatility overlays, the calm fix, 90 regime-atlas conditions, 20 gamma/panic/combination tests, macro regimes, the weather switch, rule A regimes (NEXT11), T5 and follow-through days.
      - None cut the worst drop by more than it cut the return, in both halves and against random timing.
      - Why: the worst drops start in calm markets (2015-07, VIX 11.95), and warning signals fire late and stay on into the rebound.
      - The one tested thing that cuts the worst drop is a second engine that earns in other markets: row 3's worst 6-month window was -12.8%, vs -22.7% for row 2.
    - **The blocker is the MNQ minimum.**
      - FINRA's intraday margin rule replaced the $25,000 pattern-day-trader minimum (SEC approval 2026-04-14, effective 2026-06-04), and tastytrade adopted it on 2026-06-04.
      - So rule A on QQQ shares (same signals, exact size, no minimum) is worth one test.
      - Catches: taxes (MNQ has 60/40 and no wash-sale rule; QQQ day trades are short-term with wash-sale rules), and netting against the core's QQQ (the core can hold QQQM instead).
    - **Cost guard:** pause rule A when its 60-day average cost is above 0.04 band units (a band under about 60 points for MNQ). Today the cost is about 0.012-0.02; in 2015-2017 it was 0.17-0.20. A return to "the old scale" then turns rule A off automatically.
    - **Next (NEXT18):**
      - Q1: rule A on QQQ shares (feasibility, plus the NEXT16 columns at real QQQ prices and costs).
      - G1: the cost guard at real MNQ costs.
      - A one-way row switch.
      - The anatomy of row 2's worst drop, and a market-weather table (information only).
      - Two new versions.
- **Round NEXT18 (2026-12-22): rule A in QQQ shares (Q1), an "old scale" guard (G1), a one-way row switch, where the worst drop comes from:**
  - **Q1 (rule A in whole QQQ shares, same signals, real QQQ costs): not feasible, and does not pass.**
    - **Feasibility:**
      - Day trading is allowed: tastytrade dropped the $25,000 minimum on 2026-06-04, and a margin account needs $2,000.
      - No file confirms that the account is a margin account or that shorting is allowed.
      - Buying power fails: at tastytrade's 2:1 for stocks, QQQ plus the core was too big on 36% of rule A days (worst 3.32x the account, 2019-12-26). Today's wide band needs only about 0.7x for rule A.
    - QQQ matched NQ at 0.9999 correlation over the last month's 11 trades. QQQ's real cost per trade is about 40% of MNQ's in every year.
    - **Results (row 2 / row 3 MNQ at today's cost share / Q1 at real costs):**
      - 2014-12 to 2026-12: 14.09% / 18.64% / 17.39%.
      - 2020-26: 14.40% / 15.39% / 19.62%.
      - 2026: 9.25% / 6.36% / 25.90% (flag).
      - Worst drop: -29.6% / -13.7% / -15.0%.
      - Timing test worst 10%: -29.6% / -22.6% / -22.6%.
      - Stress: -21.8% / -28.2% / -31.0% (Q1 fails by 1 point).
      - At the after-paper edge: 14.09% / 13.07% / 12.22%.
    - **Flag:** Q1's 2026 lead comes from its quit score peaking at 38.8, just under 40, so it kept trading while MNQ's rule A was paused (2026-01-29 to 10-19). With a higher SEC fee, its score reached 40.1 and its 2026 fell to 9.8%. The SEC fee rates by year are from memory, and 2026's $0 is unconfirmed.
    - Shares today: 25 at $25,000, 51 at $50,000 and 83 at $80,000. Rounding moves the size by under 0.03 points.
  - **G1 (pause rule A when its 60-day cost is above 0.04 band units):**
    - **MNQ at real costs gives a silly result as set:** the quit rule pauses rule A in 2016-05 and it never restarts. That gives 8.33% a year with 3 trades in 12 years, at every guard line.
    - The common-sense version leaves paused signals out of the quit score: 9.80% a year (2014-26) and 11.79% (2020-26), both below row 2.
    - Since 2020-12, G1 would have paused MNQ on 34% of days at 0.04, and on 0% at 0.06. MNQ's real cost has been about 0.03-0.05 band units.
    - Q1 with G1 at 0.04: 17.75% / -13.96%, never pausing after 2020-12.
  - **Row switch (done, now one-way):**
    - Row 3 starts the month after the account reaches the row 3 minimum at the 12-month average band (2 x band / 0.0069), then stays on.
    - Rule A is skipped in any month when 1 MNQ is more than 1.0% of the account per band unit.
    - **Flag:** an account between the start line and the skip line would run core 0.10 alone (8.38% a year in 2014-26, vs row 2's 14.09%).
  - **Row 2's worst drop: -31.23% (2015-07-20 to 2016-06-27), while QQQ fell only 9.32%.**
    - 57% came from the August 2015 crash, which the core entered at 1.62x QQQ.
    - 43% came from the chop after it: 13 switches in or out. Days in averaged -0.09% a day; on days out, QQQ gained 0.20% a day.
    - **2020:** -28.30% (02-19 to 03-25). The core entered at 1.80x QQQ, and 63% of the fall came before 02-28.
  - **Weather, 2015-01 to 2026-12** (average month / losing months for core 0.20 alone, rule A alone and row 3):
    - Wild (21 months): +1.59%/29%, +1.01%/24%, +1.83%/24%.
    - Choppy (21): +0.71%/38%, +0.87%/38%, +1.09%/33%.
    - Calm uptrend (39): +1.72%/36%, +1.17%/36%, +2.25%/23%.
    - Normal (63): +1.10%/38%, +0.43%/44%, +1.10%/33%.
    - The groups are small, so no rule follows.
  - **Housekeeping:**
    - Own-account versions: 8.
    - NEXT18_REVIEW.zip: 24 files, clean. The zip script first pointed at last round's folder and included a private script; it was fixed and the zip rebuilt.
    - Nothing ordered or bought.
  - **Cloud reading:**
    - **Agree with all three flags:** Q1's 2026, G1's silly MNQ result, and the start/skip mismatch. The core did not change this round.
    - **Q1's one real finding:**
      - QQQ's costs scale with price, so its real-cost history (17.39%) holds up far better than MNQ's (11.20%, NEXT16).
      - It fails on buying power in calm years, not on edge.
      - It can come back only if the account is confirmed as a margin account with shorting, and rule A is capped to the buying power left after the core.
    - **At the after-paper edge,** every rule A row earns a little less than row 2 (12.2-13.1% vs 14.1%), with much smaller drops. Rule A is now mainly a drop-reducer.
    - **Drop G1:** at 0.04 it pauses rule A while rule A is still profitable, and at 0.06 it never acts after 2020-12.
    - **Quit rule at real costs:** after a long bad stretch the score can grow so far that rule A never restarts. This only matters for the hypothetical real-cost past (MNQ began in 2019), so keep the rule as written.
    - **Start/skip fix:** in any month rule A does not trade (skip line or quit pause), run row 2 (core 0.20) instead of core 0.10 alone. One test in NEXT19 (R3C).
    - **Faster brakes:**
      - The anatomy points at one untested mechanism: the core enters sudden crashes at 1.6-1.8x because its 60-day swing measure reacts slowly.
      - C1 sizes from the larger of the 10-day and 60-day swings.
      - It is one test set in advance, judged on QQQ 2000+ and the S&P 500 1976+, both halves, both fills.
      - The earlier 22 volatility rules were thresholds, and the calm fix was a floor; neither was this.
    - **Drew asked why paper:**
      - The backtest is the proof, and paper is only Drew's own real-money switch.
      - What is left before real money is execution: the account type, the trade list, and a core chart check. NEXT19 builds a core chart kit.
- **Round NEXT19 (2026-12-22): where we stand, core chart kit, C1, R3C:**
  - **Admin:**
    - Part 0 did not run (no REAL MONEY: YES), so everything stays paper. Nothing was ordered or bought.
    - Own-account versions: 10. NEXT19_REVIEW.zip: 23 files, clean.
  - **Where we stand (2026-12-21 close):**
    - Row 2 is IN through the 12-month rule (QQQ +12.0% over 12 months).
    - The 200-day band has been OUT since 11-16: QQQ $677.99 vs its 200-day line $685.56. It goes back in above $692.42.
    - The 60-day swing is 34.1%. The engine holds 0.74x (74% QQQ / 26% SGOV); today's target is 0.59x. The size changes only on a 0.25x move.
    - Flag: the new paper book EITHER20 buys to 0.59x on 12-23, below the engine's 0.74x.
  - **Paper books since they opened:**
    - EITHER30 and ROC12_30: +1.67%.
    - QQQ buy and hold: +1.19%.
    - CORE30, CORE25 and CORE15: +0.27%.
    - Old G4 MNQ book: -22.61%.
    - Real money: none.
  - **Row 2's trading:** 3.0 switches and 4.9 resizes a year (2015-2026), about 7.9 trades a year.
  - **Data spend:** about $102.75 of Databento's $125 free credit, so $0 out of pocket is expected. To be confirmed on the billing page.
  - **Core chart kit:**
    - core_check_tradingview.pine draws only.
    - A Python copy of its logic matched the engine's IN/OUT on all 6,738 days (2000-03 to 2026-12).
    - It needs dividend-adjusted prices: raw prices disagree on 47 days (5 since 2020).
    - It has not yet been run on TradingView.
  - **C1 (size from the larger of the 10-day and 60-day swings): FAIL, 7 of 8.**
    - The worst drop was smaller everywhere, and every named shock was 3-9 points smaller (QQQ 2020 with next-day fills: -22.6% vs -29.6%).
    - The miss: QQQ with next-day fills, 2013-07 to 2026-12. Return fell from 16.96% to 14.52% a year, and return per unit of drop from 0.57 to 0.55.
    - Trades: 12.5 a year vs 7.1.
  - **R3C (in a row 3 month without rule A, the core runs at 0.20): PASS.**
    - 2014-12 to 2026-12: 19.02% a year (row 2 14.09%, row 3 18.64%).
    - Worst drop -17.95%; timing test worst 10% -26.6%; stress -28.2%.
    - At the after-paper edge: 15.37% (row 2 14.09%, row 3 13.07%).
    - Flags: dial 0.20 was used in only 9 months (2026-02 to 10), and the skip-line case never triggered in 2014-2026.
    - Now in the rulebook and in core_choice.py.
  - **Cloud reading:**
    - **C1:** agree with the FAIL.
      - Its effect matches holding less: about 3.4 points less drop for about 2.4 points less return a year in 2013-2026.
      - It also doubles trades.
      - With 100+ signals and C1 all failing, the dial is the only reliable drop lever. No retest.
    - **R3C:** agree with the PASS. It keeps the risk budget constant when rule A stops, so it is the row 3 version to use once the account reaches the minimum.
    - **Paper books:**
      - EITHER20 should copy the engine's current holding (0.74x), so the book and the backtest stay identical.
      - Retire the G4 MNQ book (a failed forward test from the prop phase).
      - Freeze the redundant reference books, and keep EITHER20 and QQQ buy and hold.
    - **Research status:**
      - The plan is final: row 2 now, and R3C once the account reaches the row 3 minimum.
      - The open queue is the core rule on Bitcoin (free; a possible second engine with no size minimum, but a short history) and B5 on more ETFs (low value).
      - A capped Q1 returns only if a margin account with shorting is confirmed.
    - **Next:** an ORGANIZE round, then run mode with check-ups every 3 months. The ORGANIZE round covers:
      - a file map;
      - archive moves only (no deletions);
      - retiring the old books and jobs;
      - START_HERE, RUN_MODE, a check-up prompt and a rule A start checklist.
- **CORE screen check (2026-12-22, 1:25 PM CT, preliminary, paper):**
  - **Followed line (through 12-22):** CORE OR 12-MONTH 0.30 (EITHER30). It is IN, holding 94% QQQ / 6% SGOV against a target of 0.88x, so HOLD (a 0.07x move, under 0.25x).
  - **Reference line:** the band-only CORE 0.30 is OUT (100% SGOV).
  - **Prices:**
    - QQQ $667.42 live; 200-day line $685.88 (-2.7%); back in above $692.73.
    - 12-month change +8.9%. It would turn negative below about $612.87; that line moves daily.
    - 60-day movement 34.2%.
  - **Paper books** ($5,000 each): EITHER30 +1.67%, CORE30 +0.27%.
  - **From 12-23:** the followed line becomes CORE OR 12-MONTH 0.20 (EITHER20), with a target of about 0.58x at today's movement.
  - **Cloud explanation to Drew:**
    - The screen shows the two building blocks (the 200-day rule and the 12-month rule) and the combined rule. Only the combined rule is followed.
    - At 0.30, 2000-03-08 to 2026-12-17: the combined rule made 13.87% a year with a -41.91% worst drop, vs 10.82% and -41.45% for the 200-day rule alone.
    - Rule A waits only for the account to reach the row 3 minimum. The only steps left are Drew's chart check and, if a margin account with shorting is confirmed, a capped Q1.
    - A small screen add-on was requested: only the followed line, its own settings in the header, one plain line per rule with its trigger price, and a rule A status line.
- **Screen add-on done (2026-12-22), plus cloud gap review:**
  - **New CORE screen:** shows only the followed line (CORE OR 12-MONTH, dial 0.20, paper book EITHER20) from 12-23, with the old lines under "for reference only".
  - **Preview at 2:14 PM CT:**
    - QQQ $666.54. 200-day rule OUT: -2.8% from its line of $685.87; back in above $692.73.
    - 12-month rule IN at +8.7%; it flips below about $613.09, a line that moves daily.
    - Target 0.58x. Rule A health score 8.4.
  - **Gaps found by the cloud review:**
    1. **No order math for the real account.** The screen sizes only the $5,000 paper book, so the owner has no share counts for their own account.
    2. **Wrong line recorded.** The automatic 2:40 PM job still records only the old 0.30 band-only line.
    3. **Paper book starts off the backtest.** EITHER20 buys the 0.58x target, but the backtest holds 0.74x (no 0.25x move since its last resize). Copying 0.74x keeps the book and the backtest identical trade for trade.
    4. **Rounding.** At about $667 a share, 1 QQQ share is 13.3% of a $5,000 paper book, so whole-share rounding can be up to 6.7 points off the target. The paper book is only a check, so it should hold the exact %.
    5. **Drift not checked.** Nobody has checked whether the backtest holds a fixed % between trades or lets the shares ride. A real account lets them ride.
    6. **TradingView not set up:**
       - The core chart script has not been added.
       - The rule A chart was last seen on SPX with delayed data (NEXT13), and the NQ chart check was never confirmed. It is needed only when rule A starts.
    7. **Missed runs.** Nothing yet catches up a 2:40 or 3:20 PM run missed while the PC was off or asleep.
  - **Share math (example per $10,000 at the preview prices, 58%):**
    - QQQ: 9 shares, $5,998.86 (60.0%), using nearest whole-share rounding. Rounding down gives 8 shares (53.3%).
    - SGOV: 39 shares, $3,912.09.
    - Cash left: $89.05.
    - At the 0.20 dial, QLD starts when the 60-day swing is below 20% and reaches 100% QLD at 10%.
    - Row 2 never borrows, so it works in a cash or a margin account.
  - **Next prompt (NEXT20), one paste:**
    - a YOUR ORDER block on the CORE screen. The account value is typed at the prompt and never saved; a 12345 search test proves it.
    - the 2:40 job records the followed line;
    - EITHER20 copies the backtest holding and holds the exact %;
    - the drift check;
    - missed-run catch-up and early-close times;
    - a TradingView backup: the core chart shows the screen's HOLD NOW with the 0.25x rule replayed, with ADJ on and off expectations and a copy-script icon;
    - the ORGANIZE round (skipped if already done) and the run-mode documents.
- **Round NEXT20 (2026-12-22): order math, fixes, chart backup, organize, run mode:**
  - **Admin:**
    - Nothing was deleted, ordered or bought.
    - 87 moves (49 Desktop items), each listed in the archive's MOVED.txt.
    - Review zip (29 files) is in reports\; the leak scan is clean.
    - The monthly private check says row 2.
  - **YOUR ORDER (on the screen from 12-23):**
    - It takes the typed account value and shares.
    - It gives whole QQQ/QLD shares (nearest, no margin), SGOV for the rest, and SELL lines first.
    - Tested at $10K, $50K and $100K for 58%, 130% and OUT.
    - The typed value is never saved: a search for 12345 found 0 hits.
  - **2:40 PM job:** now records the followed line in core_line_log.csv. The old 0.30 line runs only as reference.
  - **EITHER20:** copies the backtest, buying 0.74x at the 12-23 close instead of the 0.59x target.
  - **Chart script vs engine:**
    - With adjusted closes: 0 differences on every line over 6,739 days (2000-03-08 to 2026-12-22).
    - Unadjusted: 47 days differ on IN/OUT and 1,510 on size.
  - **Fixed % vs shares riding** (2014-12 to 2026-12, close fill):
    - 11.99% vs 12.04% a year; worst drop -31.23% vs -31.18%.
    - Same trade days, so the book lets shares ride.
  - **Missed runs:** 2026-11-30 (PC asleep) and the 11-27 opening decision. Jobs now catch up, and the books fill missed days in order.
  - **Jobs:**
    - Running: 2:40 decision, 11:40 early-close decision, 3:20 books, nightly local backup, Sunday core backup, daily NQ minute save.
    - Disabled, not deleted: three old forward-test jobs and two YouTube channel jobs.
  - **Frozen books:** most ended between 0% and +0.43%; G4 MNQ ended at -26.97%.
  - **Open from the report:**
    - The Pine script was not compiled.
    - A private sizing file sits on a cloud-synced Desktop.
    - The row check's band data ends 2026-12-17.
    - The first scheduled 3:20 PM run on the full path is 12-23.
    - The rule A real-time data price was not re-checked.
    - Popup wording is outdated.
  - **Cloud reading:**
    - **Correction (fill basis):**
      - Row 2's headline (14.09% a year 2014-12 to 2026-12, worst -29.57%) uses next-day fills, the engine default.
      - Same-day trading at 2:40 PM matches the close-fill case: 11.99% (2014-12 to 2026-12) and 10.18% (2000-03 to 2026-12), worst drop -31.2% (2015-07 to 2016-06).
      - The next-day edge came after 2014. The implied 2000-03 to 2014-12 gap is about -0.16 points a year, close to even, so it is no reason to delay trades.
      - Planning numbers: about $81-95 a month per $10,000. $6K a month needs about $633K-740K with row 2 alone.
      - Row 3 and R3C are to be re-run with close fills on the core part.
    - **TradingView free plan:**
      - Third-party sources (Oct-Nov 2026) give Basic 2 indicators per chart, 1 saved layout and 5,000 bars. Volume uses a slot.
      - One script at a time is enough: the core script on QQQ 1-day now, the NQ script only once rule A starts.
      - Dividend adjustment on Basic is unconfirmed. The script should request adjusted data itself, show which it got, and fall back to the CORE button for size.
    - **NQ data process:**
      - A free overlap test of Yahoo vs Databento. Pass: band within 1% on average, no day more than 3% off, and at least 95% of trades the same.
      - If it passes, the row check and the health score extend with the daily Yahoo save after 12-17.
      - A gap guard for missed days.
      - A free Databento quote for a top-up before the row 3 switch; buy only on BUY DATA: YES.
    - **Flags:**
      - Confirm the two disabled YouTube jobs came from the trading research; otherwise re-enable them.
      - Move the private sizing file off the synced Desktop.
    - **Next:** NEXT21 (NQ data process, one-script TradingView, close-fill numbers, small fixes).
- **Round NEXT21 (2026-12-22): NQ data process, one-script chart, same-day numbers:**
  - **Admin:** nothing was bought, sent or deleted. The review zip (28 files) is in reports\. Leak scan clean.
  - **NQ data on hand:**
    - Databento 1-minute: 2014-01-02 to 2026-12-18. Clean days run to 12-17, with 6 missing, all in 2014.
    - Yahoo NQ=F minutes: 2026-11-08 to 12-22, none missing.
    - Health-score shadow trades: 13, from 12-01 to 12-22.
  - **Overlap test: FAIL on 12 comparable days:**
    - The band passed: average gap 0.35%, worst day 1.87%.
    - Trades: 9 of 11 the same (82%, against the 95% needed). All three mismatches fell on the December contract switch (12-14 to 12-16).
    - The row check and health score stay on Databento: health 9.1 as of 12-17. The Yahoo score (8.7) is shown as information only.
  - **Gap guard is on:** missed days refill from up to about 30 days back.
  - **Databento quote:** 12-18 to today about $0.02; one month about $0.17. Recommended: a single top-up just before the row 3 switch.
  - **Same-day (close fill) numbers:**
    - 2014-12 to 2026-12: row 2 11.99% / -31.23% (37% losing months); row 3 17.73% / -15.25%; R3C 18.04% / -18.38%.
    - Row 2, 2000-03 to 2026-12: 10.18% / -31.23%.
    - Next-day ends of the range: 14.09%, 18.64%, 19.02%. With next-day fills the script matches earlier rounds to the cent.
  - **Privacy:**
    - The private sizing file moved off the synced Desktop.
    - The cloud-uploading backup now refuses the private folder; the local nightly backup keeps private files.
  - **Charts:**
    - The core chart table shows ADJ ON/OFF and points to the CORE button for size when ADJ is off.
    - One Pine v6 fix in the rule A script.
    - The docs now say to run one script at a time.
    - For 12-23: hold 0.74x for any close between about 619 and 695.
  - **Other:**
    - The two YouTube channel jobs were made for research (R11), so they stay off.
    - Popup wording fixed.
    - The 12-23 runs are item 7 of the check-up.
    - YOUR ORDER test (made-up $50,000): BUY 55 QQQ, BUY 131 SGOV; the typed value appears in no log.
    - Live NQ chart data: TradingView lists $7.00 a month for CME real-time (other sites say $9.95), plus a paid TradingView plan.
  - **Cloud reading:**
    - **Error:** the "$ a month per $10,000" column used the average month. The compound rate gives:
      - row 2: $95 (2014-26) and $81 (2000-26);
      - row 3: $137;
      - R3C: $139.
      - The "$6,000 a month" column is right.
    - **Buy-and-hold yardstick:**
      - A cloud estimate from QQQ's published yearly total returns, to be confirmed on the same data: about 17.7% a year for 2014-12 to 2026-12, worst about -35% (2021-11 to 2022-12).
      - Row 2 trails it by about 6 points a year in 2014-26, with a similar worst drop.
      - Over 2000-03 to 2026-12, row 2 beats it: 10.18% vs 7.61%, and -31% vs -83%.
      - R3C matches its 2014-26 return with about half the drop.
    - **Why rule A is parked, in dollars:**
      - Its worst stretch was about 34.6 band units (-23.9% at 0.69%). With 1 MNQ that is about $12,000 at the 12-month average band and about $19,100 at today's band.
      - Minimum accounts (average band / today's band): 0.69%: $50,300 / $80,000. 1.0%: $34,700 / $55,200. 1.38%: $25,150 / $40,000.
      - 1 MNQ on $25,000 means a worst stretch of about -48%; on $12,500, about -96%.
    - **Acceleration levers:**
      - money added;
      - real money (a decision only the owner makes);
      - the dial: 0.30 gave 17.41% / -36.3% with next-day fills (NEXT16 menu);
      - rule A at the right size;
      - row 6 (core 0.20 + 1.38%): 36.74%, timing test worst 10% -41.0%, stress -52.2%, next-day fills;
      - capped Q1 (rule A in QQQ shares, any size; needs a margin account with shorting): not yet tested.
    - **Next:** NEXT22, which will:
      - put everything on one same-footing menu with QQQ buy-and-hold as the yardstick;
      - add capped Q1 and earlier MNQ starts;
      - show privately which rows the account qualifies for;
      - fix the $ a month column.
- **Round NEXT22 (2026-12-23): one menu against buy and hold:**
  - **Admin:** backtests only; nothing switched or bought. The review zip (13 files) is clean. Private results are kept off the record.
  - **Yardstick, QQQ buy and hold (same data and dividends):**
    - 2014-12 to 2026-12: 17.51% a year; worst -35.1% (2021-12 to 2022-11); 23.5 months below a past high; 37% losing months. The cloud estimate of 17.7% was close.
    - 2000-03 to 2026-12: 7.65% a year; worst -83.0% (2000-03 to 2002-10); 178.8 months below a past high.
  - **Menu (2014-12 to 2026-12, close fills, real historical costs, quit rule on).** Return a year is full edge / after-paper edge where both are given. Timing is the timing test's worst 10%.

    | Row | Return a year | Timing | Stress | $ a month per $10K |
    |---|---|---|---|---|
    | QQQ buy and hold | 17.51% | -35.1% | -34.8% | $135 |
    | Row 2 (core 0.20) | 11.99% | -31.2% | -27.2% | $95 |
    | Core 0.25 | 13.44% | -36.2% | -32.3% | $106 |
    | Core 0.30 | 14.44% | -39.4% | -35.2% | $113 |
    | R3C on MNQ | 11.51% / 11.39% | -32.3% | -56.4% | $91 |
    | Core 0.20 + MNQ 0.69% | 10.49% | -37.5% | -58.6% | $84 |
    | Core 0.20 + MNQ 1.38% | 8.83% | -45.5% | -90.0% | $71 |
    | Capped Q1, core 0.20 + QQQ 0.69% | 18.89% / 15.28% | -35.4% | -43.6% | $145 |
    | Capped Q1, core 0.20 + QQQ 1.38% | 19.48% / 15.67% | -35.6% | -60.0% | $149 |

    - The earlier-MNQ-start rows equal R3C on this history: in 2014-17, one MNQ was always under both lines.
  - **Why MNQ fell:**
    - In 2014-17, real costs were about 0.2 band units a trade, so the quit rule kept rule A paused in 127 of 145 months. At today's cost share, R3C was 18.04%.
    - The -56% to -90% stress results come from that expensive stretch.
  - **Capped Q1:**
    - Smallest account is $2,000 (the margin minimum).
    - The 2:1 margin cap binds on 74-100% of trade days, cutting size by 29-63%. Uncapped, the 1.38% row made 30.89%.
    - Signals still come from NQ, and fills are NQ prices scaled to QQQ. QQQ borrow is unchecked.
  - **Pre-written pick:**
    - Within 30%: none (closest -30.8%).
    - Within 40% and 50%: buy and hold, which has no exit (-83% in 2000-02).
    - Best non-yardstick row: capped Q1 (15.28-15.67% after-paper).
  - **Cloud reading:**
    - On 2014-26, no row beats buy and hold at the after-paper edge.
    - Core 0.30 is beaten by buy and hold on both return and timing-test drop in 2014-26. The core's case rests on 2000-26: 10.18% vs 7.65%, -31% vs -83% at 0.20; and 13.87% / -41.91% at 0.30 with next-day fills.
    - Rule A at small accounts: the after-paper QQQ-share version adds about $24 a month per $10,000 over row 2, or $6 over dial 0.30, for half-hourly checks. It is not worth the effort until the account is much larger, so it stays parked.
    - Years until $6,000 a month, starting from $10,000, if the 2014-26 returns repeat:

      | Line | Adding $500/mo | $1,000/mo | $2,000/mo |
      |---|---|---|---|
      | Core 0.20 | 21.2 years | 16.4 | 11.8 |
      | Core 0.30 | 17.6 | 13.7 | 9.9 |
      | Buy and hold | 14.4 | 11.3 | 8.2 |

    - Contributions, not strategy tweaks, set the pace at this size.
    - Owner feedback: unclear how the two strategies fit; thought rule A was only for prop firms; places orders manually, so the YOUR ORDER questions are unwanted.
    - Owner's choice is pending: stay at 0.20, dial 0.30, or buy and hold.
  - **Next:** NEXT23 – simplify the button (drop YOUR ORDER) and apply the owner's line choice.
- **Owner direction (2026-12-23), after NEXT22:**
  - The main account runs the core only, at dial 0.30, from the next trading day.
  - Rule A is out of the main account: no MNQ, no QQQ-share day trades, no combined rows. Day trading is allowed only in a separate bucket where the most that can be lost is prop fees or a small fixed options budget.
  - **Owner's question: why does rule A fail at prop firms?** From NEXT6-NEXT10:
    - A Topstep 50K account is closed at a $2,000 loss (its Maximum Loss Limit; the profit target is $3,000). Even at 1 MNQ, a normal losing trade costs $200-$600, and the worst stretch was -$5,864 (2025-04-25 to 2026-01-30, stress). Sizing the worst drop to fit the limit gave 0 contracts.
    - All accounts take the same trades, so they pass and fail together.
    - With Topstep's official rules, 2020-12 to 2026-12 at 3 MNQ:
      - +$280 to +$587 a month;
      - nothing paid in 2024 or 2025;
      - the fee hole reached -$18,016 (2023-07 to 2026-03).
    - The same trades in an own account under stress made about +$1,155 a month, for a worst drop of about -$17,500.
  - **Corrections:**
    - The cloud told the owner that prop fees cost more than they pay out. That was too simple: rule A at Topstep was slightly positive on average, but unreliable (ahead after 6 months in only 25% of 1,000 replays).
    - The NEXT21 entry converted rule A's -34.6 band-unit worst stretch (2025-05 to 2026-01) to about $12,000-$19,100 at 1 MNQ. That conversion uses the whole day's average band, which was flagged as extreme at the time. The dollar test of the same stretch was -$5,864 per MNQ (NEXT10). The NEXT22 private dollar figure was converted the same way, so it is also too high.
  - **Never tested for prop:**
    - the micro S&P (MES); rule A makes money on ES after costs (NEXT7);
    - one account at a time under a fixed monthly fee budget;
    - a static (non-trailing) drawdown account.
    - Rule A traded with same-day QQQ options, where the loss is capped at the premium, has also never been tested. Real option data needs a cost quote first.
  - **Next, NEXT23:**
    - Apply dial 0.30 and the simpler button.
    - One last prop test:
      - 1 MNQ or 1 MES on Topstep 50K or 150K, plus a static 50K if Topstep's own pages offer one;
      - one account at a time, with a $200 a month fee budget;
      - picked on 2014-2020, judged on 2020-12 to 2026-12.
      - To pass it needs all four: at least +$300 a month after all fees under stress; ahead after 12 months in 70% of 1,000 replays; better than random directions in 99% of runs (stricter, since about 57 prop versions will have been tried); and a fee hole no deeper than 12 months of budget.
      - A fail closes prop for good.
    - Options get a plain summary and a free data quote only.
- **Owner direction (2026-12-23, later): beat buy and hold.**
  - The owner says the core is close to buy and hold and wants a higher-return strategy, "not holding back".
  - **Evidence on trading for a living, shared with the owner:**
    - Brazil: among people who day traded equity futures for 300+ days (2013-2015, 19,646 people), 97% lost money and 1.1% earned more than the minimum wage (Chague, De-Losso and Giovannetti, 2019).
    - Taiwan, 1992-2006: under 1% of day traders were predictably profitable after fees (Barber, Lee, Liu and Odean, 2014).
  - **Already failed in stocks:**
    - S&P 500 volume-expansion breakouts (F23): 0 of 24; strong before 2016 only from survivorship.
    - T1-T5: 5 versions.
    - Seven published anomalies (F27): about nothing after 2004.
  - **Never tested:**
    - small caps ($300M-$2B), flagged in F23;
    - earnings-gap event trades with stops (F35/F36 were planned but never run).
    - Both were blocked by the lack of survivorship-free data.
  - **NEXT24 (after NEXT23) – data step first:**
    - Sharadar prices: $39 a month in the record.
    - Norgate US Platinum: $630 a year, with a 21-day trial that covers 2 years of history.
    - Earnings dates come from EDGAR 8-K Item 2.02.
  - **NEXT24 – the three strategies, fixed in advance, two versions each:**
    - **E1, earnings gap:**
      - Entry: the stock opens at least 10% higher on 3x volume and closes in the top half of the day's range.
      - Stop: the gap day's low.
      - Exit: a close below the 10-day or the 20-day average.
    - **E2, quiet-then-breakout:**
      - The stock is in the top 10% by 3-month gain.
      - ATR(10) is below 0.75 x ATR(50).
      - Entry: a close above the 20-day high on 2x volume, while the S&P 500 is above its 200-day average.
    - **E3, pullback:**
      - Universe: the top 1,000 stocks by dollar volume.
      - The stock is above its 200-day average and RSI(2) is below 5.
      - Entry: a limit order 0.5 ATR below the close.
      - Exit: a close above the 5-day average, or after 10 days.
      - The two versions run with and without the market filter.
  - **How NEXT24 is judged:**
    - The version is picked on 2004-2014 and judged on 2015-2026, with double slippage.
    - To pass it must:
      - beat QQQ buy and hold's return with no deeper worst drop;
      - beat random entries 99% of the time;
      - be up in 8 of 12 years, and stay ahead without its best year.
    - If all three fail, the rulebook gets "STOCK PHASE CLOSED".
- **Round NEXT23 (2026-12-23): core 0.30 live line, PROP CLOSED, options quote:**
  - **Core:**
    - Dial 0.30 runs from the 12-23 2:40 PM decision. No 0.20 trade was ever placed.
    - Paper books: EITHER20 is frozen with no position. EITHER30 starts fresh at $5,000.
    - The screen now shows only the answer, the holdings and the reason. YOUR ORDER and the rule A line are gone.
  - **Dial 0.30, deciding at 2:40 PM and trading before the close:**
    - 2014-12..2026-12: 14.4% a year, worst drop -39.4% (2015-07-20..2016-06-27), $113 a month per $10,000.
    - 2000-03..2026-12: 12.6% a year, worst drop -42.4% (2007-10-31..2009-05-22), $100 a month.
  - **First screen (7:27 AM, preliminary): TRADE, hold 97% QQQ and 3% SGOV.**
    - 200-day rule: OUT (-1.1% vs $685.56; IN above $692.42).
    - 12-month rule: IN (+12.0%).
    - Size: 0.30 / 34.1% = 0.88x. The 97% is the line's current holding (0.97x). 0.88x is within the 0.25x band, so the line is unchanged.
    - Yahoo was missing the 12-22 close that morning.
  - **Prop: FAIL, so PROP CLOSED.**
    - The pick rule chose Topstep 150K with no activation fee. It costs $229 a month, over the $200 budget; Claude Code caught this flaw itself.
    - The best affordable version (NQ, 50K Standard) lost $14 a month over 2020-12..2026-12 under stress:
      - payouts in 3 of 73 months, with a longest gap of 37 months;
      - ahead after 12 months in 8.7% of 1,000 replays (bar 70%);
      - 93.7% vs random directions (bar 99%).
    - Reason: at 1 contract, rule A makes about $225 a month at best in real dollars. A $3,000 target takes about a year of fees, and the $2,000 trailing limit ends most accounts first.
  - **Options quote (nothing bought):**
    - Same-day QQQ options are on Databento from late 2022: 22 contracts a day (11 strikes, calls and puts).
    - About $2 for 1-minute bid/ask, or about $500 for 1-minute trade bars, scaled from 4 sample months.
    - The cheap figure looks wrong, so re-quote both with the same symbols.
- **Round NEXT24, Step 1 (2026-12-23): data quote; rules fixed before any data (RULES_NEXT24.md):**
  - **Sharadar Prices:** full history from 1997-12, about 99% free of survivorship bias per Sharadar.
    - $39 a month: raw files must be deleted within 30 days of cancelling; results may be kept.
    - $299 a year: the data may be kept.
  - **Alternatives:** Norgate US Platinum $630 a year (its trial covers 2 years of history). EODHD $19.99 a month (how far back its delisted stocks go is not stated).
  - **Earnings dates:** EDGAR 8-K items and filing times work back to 2004-10. Filings made during market hours are left out of E1.
  - **Known limit:** Sharadar has no delisting returns, so a stock that stops trading is sold at its last price.
  - **Cloud review:**
    - Recommends the monthly plan with a narrow delete exception (raw Sharadar files only, after a final owner OK), and moving to the yearly plan only if a strategy passes. Trading it would need ongoing data anyway.
    - Checks added before any data:
      - a delisting stress: -55% from the last price for held stocks that stop trading and are not marked as acquired (the Nasdaq correction in Shumway and Warther, 1999);
      - an EDGAR coverage check on 50 random stocks, including delisted ones;
      - a lessons file.
  - **What the failures taught (shared with the owner):**
    - Crowded markets have few edges left: published stock effects faded after 2004 (F27).
    - Data without dead stocks flatters results (F23).
    - The costs of the time matter (NEXT22).
    - Prop rules need fast, steady gains, and rule A makes slow, bumpy ones (NEXT23).
    - Accounts that take the same trades fail together (NEXT10).
    - Many tries need a higher bar.
    - Changing where we look is learning; adjusting a failed rule until it passes is luck.
- **Sharadar plan check (2026-12-23, from the owner's copy of the pricing page):**
  - Prices: 5 years $9 a month or $99 a year; 10 years $19 or $199; full history $39 or $299.
  - Bundle: full history $69 or $499.
  - The NEXT24 rules pick on 2004-2014, so only full history works (10 years reaches back only to about 2016).
  - The Prices plan has no corporate-actions table. For the dead-stock stress, "acquired" therefore means EDGAR shows a merger proxy (DEFM14A), a tender-offer response (SC 14D9) or an 8-K Item 5.01 in the 12 months before trading stopped.
  - Yearly beats monthly after about 8 months ($299 / $39). So: monthly to test, and yearly only if a strategy passes.
- **Data quality and free options (2026-12-24, owner's question):**
  - **Sharadar Prices:**
    - Third-party listings confirm 1998 to the present, with delisted stocks included. Sharadar claims it is about 99% survivorship-free.
    - Limits: no delisting returns (covered by the -55% stress); possible bad ticks; it is not CRSP.
  - **Free options:**
    - QuantConnect cloud: survivorship-free US stocks from 1998, about 27,500 including delisted ones. Its security master and universe data are free in the cloud. The data cannot be downloaded, so the code must run on QuantConnect, and free accounts have limits.
    - Databento EQUS.SUMMARY: consolidated daily bars from 2018. That is too short for the 2004-2014 pick window, and delisted coverage is unconfirmed.
    - Yahoo and Stooq: no delisted stocks (the F23 trap).
    - Norgate trial: 2 years of history.
  - **Plan:**
    - Sharadar for the main test.
    - A data check before any strategy runs, with rules fixed now:
      - raw files are kept untouched;
      - only impossible rows are fixed, and real crashes stay;
      - QQQ and SPY are compared with the core's data;
      - 20 random stock-days are compared with Yahoo;
      - 10 known delistings must be found: Enron, WorldCom, Bear Stearns, Lehman, Washington Mutual, old GM, Sears, Twitter, SVB and Bed Bath & Beyond. The buyout check must tell the buyouts from the failures, and the old GM must stay separate from the new GM.
      - The run stops if more than 1% of rows need fixing or fewer than 9 of the 10 are found.
    - Any pass must be confirmed on QuantConnect's free data (a second, independent vendor) before it counts.
- **Databento for the stock test? No (2026-12-24, owner's question):**
  - EQUS.SUMMARY daily stock prices are unadjusted. Splits and dividends need the separate adjustment-factor or corporate-action datasets.
  - The documented history is about 2018 on, with a 2010 backfill unconfirmed. The NEXT24 rules need 2003 on.
  - Delisted coverage is unconfirmed.
  - The $125 sign-up credit is one set per team, and only for customers who never had an account. A second account would break the user agreement.
  - The remaining credit is kept for the QQQ options test and NQ/ES top-ups. Sharadar stays the stock source.
- **Data plan and hunt queue (2026-12-25, owner's questions):**
  - **Sharadar Fundamentals and Investors ($39 a month each, full history): not bought.** The SEC gives the same kinds of data for free:
    - insider transactions (Forms 3/4/5, quarterly data sets; data.gov lists 2006 Q3 first);
    - financial statements (XBRL data sets from 2009 Q1; companyfacts API with no key);
    - 13F holdings.
    - Sharadar's versions are cleaner and go back further. Buy them only if a test needs pre-2009 fundamentals.
  - **Why Sharadar Prices:** the record listed it for F35/F36 in 2026-10, and NEXT24 Step 1 compared vendors' own pages. It is the cheapest source with all four needs: history to 2003, delisted stocks, adjusted prices, and SEC numbers.
  - **Hunt queue:**
    1. NEXT25: E1-E3 and the options test.
    2. NEXT26: insider buying, in the same paid Sharadar month. Cohen, Malloy and Pomorski (2012) found opportunistic insider trades earned 82 bps a month abnormal (value-weighted, 1986-2007), and routine ones about 0. Their sample ends in 2007, so judge after that.
    3. Growth filters from the SEC financials, only if E1 or E2 nearly passes.
    4. QuantConnect re-run of any pass.
  - **Added to NEXT25 as information only:**
    - each strategy's monthly correlation with the core 0.30, and its result in the core's 5 worst months;
    - the mirror of E1 (earnings gaps down 10%+ on 3x volume);
    - an SEC insider data download for NEXT26.
  - If E1-E3 all fail, the rulebook gets "E1-E3 CLOSED", not "stock phase closed", so that the insider family stays open.
- **Sharadar free sample (2026-12-26, from the owner's copy of the sample page):**
  - **What it has:**
    - every table, but only the 30 Dow stocks, SPY, Berkshire's 13F holdings and the last 5 years;
    - the Tickers & Metadata and Indicator Descriptions tables in full, covering every active and delisted ticker with its first and last price dates.
  - **What else the table list shows:**
    - stock prices come unadjusted, split-adjusted and fully adjusted;
    - the corporate-actions table includes delisting reasons (the Fundamentals plan);
    - there are also an S&P 500 constituents table, an insiders table (Forms 3/4/5) and 13F tables.
  - **Verdict: it cannot run NEXT25.** It has 30 surviving giants, no dead stocks, only 2021-2026, and there is nothing to rank or randomise.
  - **Use it for a free prep round (NEXT25-PREP):**
    - From the full ticker table: count dead stocks by year, find the 10 known endings and check that SEC numbers link.
    - On the sample: check the price types around known splits (NVDA 2024-06, AMZN 2022-06, GOOGL 2022-07, WMT 2024-02) and compare SPY and the 30 stocks with Yahoo.
    - Build and debug all the code, including the insider pipeline.
  - **No peeking:** the sample years sit inside the 2015-2026 judging window, so the dry runs report counts only, with no profit numbers.
  - Buy Prices, Full History, monthly only if the prep says READY.

## Queue after F23

- F26 stock momentum (M1-M4), pre-registered in `RULES_F26.md`. It needs survivorship-free stock data, so it runs only after a data purchase.
- Before buying: a free pre-screen of published stock anomalies, using Ken French and Open Source Asset Pricing returns, which are survivorship-free.
- B5 extended to more ETFs, and the core rule applied to Bitcoin. Both are free.
- **Status 2026-12-22:**
  - F26 and the stock-anomaly pre-screen are closed with the stock phase (NEXT14).
  - Still open and free: the core rule on Bitcoin (the most useful, since it needs no size minimum), and B5 on more ETFs (low value).
  - Conditional: a capped Q1 (rule A in QQQ shares within the buying power left after the core), only if a margin account with shorting is confirmed.

## Earlier queue (done)

F23: a YouTube trader's daily volume contraction-to-expansion method. Extract his rules from the video transcripts, check the trade examples he shows, then test the rules mechanically on ETFs and on point-in-time S&P 500 / Nasdaq-100 stocks, with placebos and the corrected DSR.
