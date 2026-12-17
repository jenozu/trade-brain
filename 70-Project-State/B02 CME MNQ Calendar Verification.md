---
type: project-state
status: proposed
created: 2026-12-16
confidence: observed-export-evidence
tags: [mnq, calendar, b02, b08]
---
# B02 / B08 — CME MNQ Calendar Verification

Review date: 2026-12-16 America/Toronto (2026-12-17 UTC). Scope: B08 D5 within existing B02/B08, maintenance D07. Evidence verification only; **no permission activation, no provider access, no runtime changes, no live acceptance or task closure**. A07 is independently in progress.

## 1. Sources and provenance

Required reading: [Master Completion Checklist](https://github.com/jenozu/trade-brain/blob/2e45480b60ca63df5ca7a8fdf6d37f0e99c80839/70-Project-State/Master%20Completion%20Checklist.md); [A05 owner policy](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/docs/A05_SNR_OWNER_POLICY.md); [B08 preparation and owner decisions](https://github.com/jenozu/trade-brain/blob/47f1f558bbca379e64410be3bcb7d6250726d0d8/70-Project-State/B08%20Windows%20Acceptance%20Preparation.md); [A05 remediation](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/docs/LIVE_FIRST_SNR_REMEDIATION.md). All read via repository connector (relevant checklist/B08 sections). A05 D1–D4 remain binding; B08 D5 approves verification, not activation.

Official [CME trading hours](https://www.cmegroup.com/trading-hours) (accessed 2026-12-16 ET) provides date/product-filtered downloads, CT convention, phase legend, and holiday trade-date notes. [MNQ specifications](https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100/specs) and [Micro E-mini FAQ](https://www.cmegroup.com/articles/faqs/frequently-asked-questions-micro-e-mini-equity-index-futures.html) identify MNQ and normal Sunday–Friday 18:00–17:00 ET hours. [Equity futures overview](https://www.cmegroup.com/markets/equities/sp-500-and-nasdaq-100-futures.html) corroborates 23-hour sessions. Dynamic product-filtered rows were not independently downloaded from the web in this review; the owner-supplied original exports are the product-specific schedule evidence. No settlement or cash-market timetable substitutes for Globex.

All eight supplied XLSX files opened and inspected, including raw OOXML shared strings and cell coordinates. One worksheet each, named Trading Hours Dec 17 2026; headers A5:I5; product A6:F6 = Equities / Nasdaq / CME / MNQ / Micro E-mini Nasdaq-100 Index Futures / Futures. Each G5:I5 date header and G6:I6 state text examined. No contract month is specified: these are product-level schedule records, not proof of listed/active contract, expiration, provider identity or liquidity. Owner reports files downloaded from official calendar filtered for MNQ. Sheet date is consistent with review UTC date, not independently authenticated download time. Core metadata creator Unknown and 2020/2021 template dates are not reliable capture times. Raw workbooks remain with owner; hashes below allow exact future comparison; no workbook binary or market data committed.

| ID | Supplied filename | Calendar dates | SHA-256 |
|---|---|---|---|
| E0 | Trading Hours Export(1).xlsx | Dec 15–17 | 7f827f9e435077480decac374c6ccb585ab4e2c6bb83dd556414c29b1d9a7a00 |
| E1 | Trading Hours Export (1)(1).xlsx | Dec 25–27 | 7d29e094f50fede3b507c73403eddbf7917adbbbb7bc6a8efdc724fc24068ec0 |
| E2 | Trading Hours Export (2)(1).xlsx | Nov 25–27 | 99458d2a4aa835a76a79da207f930c7debebc2c32b56d9fa87a02354c170af9b |
| E3 | Trading Hours Export (3)(1).xlsx | Nov 27–29 | 52792c5b73189b4c836ddf5b88f66544fa3c23fa7fdc4f057684fe9d55eded7d |
| E4 | Trading Hours Export (4)(1).xlsx | Dec 24–26 | 3554301d1cf6bbc28031c6c12bd237021848ed369a1641680f3c2d85f20daa43 |
| E5 | Trading Hours Export (5)(1).xlsx | Dec 23–25 | edc9db1cb4fa7d76e9f18e17ac8a865c144c43877cad9966220812b4de0bf0b6 |
| E6 | Trading Hours Export (6)(1).xlsx | Dec 30–Jan 1 | ea50d75b6f1f8b2440c9ce3eb7b7ae648145b3d308a7c0f864e1e54eb92b3f7b |
| E7 | Trading Hours Export (7)(1).xlsx | Jan 1–3 | fa63bc40df45ea85d343a271f7a49013cccc1c51ec0b612af86ec8bcce534007 |

Eight unique binary hashes; 24 date observations, 18 unique calendar dates, 6 repeated observations across 5 dates. Programmatic equality check of trimmed decoded state strings: all overlaps match, zero conflicts. Nov 27 E2:I6/E3:G6; Dec 24 E4:G6/E5:H6; Dec 25 E1:G6/E4:H6/E5:I6; Dec 26 E1:H6/E4:I6; Jan 1 E6:I6/E7:G6. Empty entries are actually empty shared strings (one import parser exposed their shared-string indices 15/16/17; these are NOT phase codes or hours). Do not treat blank data as a closure by itself.

## 2. Schedule and phase reconstruction

CME uses Central local date in the column and a separate exchange trade-date label per transition. Table below transcribes every distinct observed date, with compact notation C=CLOSED, P=PREOPEN, O=OPEN; parentheses are trade date when different from the calendar date. All dates 2026 unless noted. Blank means no listed transition, not independent proof of CLOSED.

| CT calendar date | CT transitions and trade date | Source cell(s) |
|---|---|---|
| Nov 25 | 16:00 C; 16:45 P (Nov 27); 17:00 O (Nov 27) | E2 G6 |
| Nov 26 | 12:00 P (Nov 27); 17:00 O (Nov 27) | E2 H6 |
| Nov 27 | 12:15 C | E2 I6, E3 G6 |
| Nov 28 | blank | E3 H6 |
| Nov 29 | 16:00 P (Nov 30); 17:00 O (Nov 30) | E3 I6 |
| Dec 15 | 16:00 C; 16:45 P (Dec 16); 17:00 O (Dec 16) | E0 G6 |
| Dec 16 | 16:00 C; 16:45 P (Dec 17); 17:00 O (Dec 17) | E0 H6 |
| Dec 17 | 16:00 C; 16:45 P (Dec 18); 17:00 O (Dec 18) | E0 I6 |
| Dec 23 | 16:00 C; 16:45 P (Dec 24); 17:00 O (Dec 24) | E5 G6 |
| Dec 24 | 12:15 C | E4 G6, E5 H6 |
| Dec 25 | blank | E1 G6, E4 H6, E5 I6 |
| Dec 26 | blank | E1 H6, E4 I6 |
| Dec 27 | 16:00 P (Dec 28); 17:00 O (Dec 28) | E1 I6 |
| Dec 30 | 16:00 C; 16:45 P (Dec 31); 17:00 O (Dec 31) | E6 G6 |
| Dec 31 | 16:00 C | E6 H6 |
| 2027 Jan 1 | blank | E6 I6, E7 G6 |
| 2027 Jan 2 | blank | E7 H6 |
| 2027 Jan 3 | 16:00 P (Jan 4); 17:00 O (Jan 4) | E7 I6 |

OPEN permits matching. PREOPEN/HALT permits order management but no matching; Paused permits cancellation only and no matching; PCP (post-close preopen) permits specified GTC/GTD order management, no matching; CLOSED is final close and current-date day/GTD orders removed. Only C/P/O explicitly occur in the provided exports. Unknown states, missing transitions or contradictory evidence must fail closed, not become automatically authorized closure. CME calendar is an advertised schedule, not a real-time matching status feed. No matching does not authorize order activity. Use no-matching intervals for expected candle coverage, not order-state or trading-permission logic.

Regular schedule: Sunday–Thursday 17:00 CT / 18:00 ET open, next calendar day 16:00 CT / 17:00 ET close (Friday close through Sunday open). Weekday maintenance 16:00–17:00 CT, including observed 16:45 preopen. Sunday preopen at 16:00 CT as observed on the holiday weekends. Regular 23-hour session, 1380 scheduled minutes; no extra historical intraday halt inferred from old rules or other products. Product expiry overrides must be checked separately for exact contract.

Trade-date semantics: CME's holiday note explicitly assigns Wednesday Nov 25 evening preopening to Friday Nov 27; both Nov 25 evening and Nov 26 evening opens carry trade date Nov 27. Thanksgiving daytime interruption is PREOPEN for the same trade date, not a terminal close. Do not map exchange trade date to calendar date, deduplicate sessions by exchange trade date, join two 18:00 ET anchored segments into one giant 4h grid, or silently change existing PDH/PDL strategy definitions. Dec 23 evening maps to Dec 24, Dec 27 evening maps to Dec 28; Dec 30 evening maps to Dec 31, Jan 3 evening maps to Jan 4. Keep calendar date, exchange trade date, and strategy session identifier separate; preserve A05/B08 18:00 ET anchors.

## 3. Exact proposed UTC no-matching intervals

Converted independently using Python zoneinfo America/Chicago -> America/New_York -> UTC. All four winter events are CST (UTC-6) and EST (UTC-5). Half-open [start,end). Matching may begin exactly at end. Each proposed interval matches the coordinator candidate; no correction to UTC boundaries needed.

| Event | Start CT | Reopen CT | Start ET | Reopen ET | UTC start | UTC end | Minutes |
|---|---|---|---|---|---|---|---|
| Thanksgiving | Nov 26 12:00 P | Nov 26 17:00 O | Nov 26 13:00 | Nov 26 18:00 | 2026-11-26T18:00Z | 2026-11-26T23:00Z | 300 |
| Black Friday | Nov 27 12:15 C | Nov 29 17:00 O | Nov 27 13:15 | Nov 29 18:00 | 2026-11-27T18:15Z | 2026-11-29T23:00Z | 3165 |
| Christmas | Dec 24 12:15 C | Dec 27 17:00 O | Dec 24 13:15 | Dec 27 18:00 | 2026-12-24T18:15Z | 2026-12-27T23:00Z | 4605 |
| New Year | Dec 31 16:00 C | Jan 3 17:00 O | Dec 31 17:00 | Jan 3 18:00 | 2026-12-31T22:00Z | 2027-01-03T23:00Z | 4380 |

Thanksgiving: all 300 minutes PREOPEN (not CLOSED). Other intervals: CLOSED until Sunday 16:00 CT (22:00Z), then PREOPEN for final 60 minutes. Blank dates corroborated by bounding explicit C/P/O transitions, no standalone blank-day permission. The New Year starts at ordinary Thursday close but extends through Friday and weekend; Dec 31 itself is regular length. All four are supported by supplied CME export transitions and official legend; future Christmas and New Year remain revisable, and current schedule should be rechecked before any activation or affected provider-dependent acceptance.

### Proposed calendar configuration (review only)

Not a loadable approved-gaps file; illustrative explicit metadata wrapper prevents accidentally treating these as already approved. Contract applicability must be separately bound by implementer after identity review; MNQH27 candidate scope only, not an assumption of active contract at any given time. Separate historical seed review from live permissions.

```json
{
  "product": "MNQ",
  "exchange": "CME",
  "venue": "Globex",
  "source_timezone": "America/Chicago",
  "session_timezone": "America/New_York",
  "reviewed_on_et": "2026-12-16",
  "approval_status": "proposed_only",
  "enabled": false,
  "contract_scope": null,
  "interval_semantics": "[start,end) no matching",
  "historical_seed_candidates": [
    ["2026-11-26T18:00:00+00:00", "2026-11-26T23:00:00+00:00"],
    ["2026-11-27T18:15:00+00:00", "2026-11-29T23:00:00+00:00"]
  ],
  "future_calendar_candidates": [
    ["2026-12-24T18:15:00+00:00", "2026-12-27T23:00:00+00:00"],
    ["2026-12-31T22:00:00+00:00", "2027-01-03T23:00:00+00:00"]
  ],
  "additional_observed_regular_intervals": [
    ["2026-12-30T22:00:00+00:00", "2026-12-30T23:00:00+00:00"]
  ],
  "unexplained_omission_allowance": 0,
  "atr_only_exception_enabled": false
}
```

Existing interval-list format can be emitted only after separate approval and exact-contract/applicability/effective-date validation. No broad continuous calendar verification claimed: dates between these export windows are not directly observed. Regular-schedule fallback continues; don't extrapolate holiday permissions.

## 4. Accepted configuration comparison

Read exact [regular closures](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/config/live_approved_closures.2026-12-14_to_2026-12-23.json) blob a84922bddc3161ab23899c4d86c7044515186836: Dec 14,15,16,17,21,22,23 22:00–23:00Z and Dec 18 22:00Z–Dec 20 23:00Z. Eight intervals, last ends Dec 23 18:00 ET. E0 corroborates Dec 15/16/17 and E5 Dec 23. Other four entries not directly covered by exports, consistent with accepted regular schedule; no contradiction. Existing scope unchanged, no implied validity after last approved end.

Read exact [MNQH27 seed closures](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/config/live_seed_closures.MNQH27.json) blob 137e0c63b2957f15e894aa8244941e171a2a6b5a: both Thanksgiving candidates exactly match E2/E3 and converted endpoints. A05 previously withheld activation, and passing file grants zero permissions. New evidence addresses product-specific schedule evidence gap, not owner permission. No approval transferred to live calendar, other contracts or other dates. Christmas/New Year not present in either file. Preserve current regular config, zero unexplained gaps and disabled optional ATR-only exception. Do not silently expand horizon or convert a historical seed exception into live gap tolerance.

## 5. Shortened sessions, DST, candle validity

Accepted 4h anchors: 18,22,02,06,10,14 ET. Normal final bucket 14–17 ET (180 minutes), not UTC-aligned. For reviewed and separately authorized holiday calendar, proposed effective bucket end is min(nominal end, matching segment end). No empty buckets for entirely nonmatching time. Keep original local anchors, no carry across interruption, no padding. A holiday-clipped bucket is complete only after effective end and verified full scheduled input coverage; missing expected source rows withhold it. Validate canonical close timestamp and actual data; do not label shortened candle complete merely because a gap was observed. Do not apply to existing validators until explicit integration review; current code supports regular shortened 4h, holiday-specific clipping must be demonstrated. Native/provider/TradingView shortened-bar representation must be confirmed during authorized B08; no claim of parity from these exports.

| ET segment end | Scheduled minutes from prior 18:00 | 4h final bucket ET | Expected 1m inputs | 4h count |
|---|---:|---|---:|---:|
| Nov 26 13:00 | 1140 | 10:00–13:00 | 180 | 5 |
| Nov 27 13:15 | 1155 | 10:00–13:15 | 195 | 5 |
| Dec 24 13:15 | 1155 | 10:00–13:15 | 195 | 5 |
| Dec 31 17:00 | 1380 | 14:00–17:00 | 180 | 6 |

For 13:15 close, last 1h bucket 13:00–13:15, last 30m bucket 13:00–13:15, last 15m 13:00–13:15, 5m 13:10–13:15, 1m 13:14–13:15 (ET). For 13:00 close, ordinary smaller-frame last bars end exactly 13:00; no new 13:00 bucket. Correct effective close, no lookahead, aggregate only expected observed minutes. If canonical/native contract does not support shortened smaller frames, affected TF unavailable pending reviewed resolution; never invent a candle. Last valid close may be prior to holiday; it is not current simply because the market is closed. Require current observed completed bucket under A05 before using seeded SNR. Never use seed for context; independently complete context remains eligible under its own validated coverage/freshness rules. Legacy UTC4h storage read compatibility stays read-only.

Use IANA zones with tzdata available on Windows. Regular winter open/close UTC 23:00/22:00, summer 22:00/21:00. CT/ET differ by one hour for these dates; derive offsets per timestamp, not fixed subtraction. 2026 Nov 1 fall-back and 2027 Mar 14 spring-forward occur in weekend closure; next Sunday 18:00 ET shifts UTC anchor. Synthetic regression must include both; no duplicate UTC instants, no phantom DST candles; local anchors unchanged.

## 6. Synthetic regression requirements

Requirements, not implemented or executed repository tests. Local evidence computations executed: all 8 files read, product assertion, shared-string extraction, overlap equality assertion, four zoneinfo conversions and duration/bucket arithmetic. No provider data used.

| ID | Fixture and acceptance expectation |
|---|---|
| CAL01 | Parse all 24 date cells, dedup 6 repeats; zero contradictions; conflicting duplicate, product mismatch, unknown state, missing transition or blank-only window cannot authorize gap. |
| CAL02 | Regular winter and summer weekday + weekend schedules; 1380 expected minutes; no matching during preopen; 16:45 CT weekday and 16:00 CT Sunday preopen not OPEN. |
| CAL03 | Thanksgiving boundaries exactly 18:00Z/23:00Z; 17:59Z minute expected, 18:00Z not expected only under approved calendar, 23:00Z expected; preopen throughout; both opens trade date Nov 27 but separate session anchors. |
| CAL04 | Black Friday boundaries 18:15Z and Nov 29 23:00Z; Sunday PREOPEN 22:00Z; 3165 minutes without matching; reopen minute expected. |
| CAL05 | Christmas equivalent 4605 minutes; no Dec 25/26 buckets; Dec 27 22:00Z PREOPEN, 23:00Z OPEN; first reopened minute expected; first nonmatching minute at the early close is excluded. |
| CAL06 | New Year 4380 minutes; full Dec 31 session; no Jan 1/2 buckets; Jan 3 22:00Z PREOPEN and 23:00Z OPEN. |
| CAL07 | Four shortened/regular segment counts and final bucket lengths above; 13:15 close truncates 1h/30m/4h; as-of just before/at/after close; no empty or cross-session buckets; missing last or interior expected minute fails coverage; no fabricated OHLC/volume. |
| CAL08 | DST weekend fixtures 2026 Nov 1 and 2027 Mar 14; 18:00 ET anchors map to winter/summer UTC correctly, 23-hour normal sessions, no duplicate/gap at DST transition attributable to local clock alone. |
| CAL09 | Approved half-open closures merge/dedup with regular schedule without double-counting; partial gap overlapping OPEN rejected; unknown/expired/conflicting/unapproved schedule or wrong contract gives zero new permissions. Reject unexplained omissions before, within or after known gap. |
| CAL10 | A05 same-contract suffix fallback, no default 59-minute exception, no seed-only current values; reject cross-contract/expired metadata; historical seed never contextual. Preserve 6 TF SNR math and no live omission permissions. |
| CAL11 | Independent context still available only with complete own windows; holiday-truncated or absent session level withheld unless existing strategy definition explicitly supports it. Staleness/lease and atomic publication unchanged; historical report cannot update current drawings. |
| CAL12 | B08 F16 expired/unverified calendar, F4 missing candles, F5 rollover, F12 halt; recovery requires fresh validated completed data. Test explicit approval gate, expiry and scope. Legacy UTC4h read-only compatibility unchanged. |

Implement fixtures with synthetic OHLCV and explicit UTC timestamp lists, no actual market data. Report exact combined SHA, counts and applicable CI; B08 final acceptance must still meet all relevant gates.

## 7. Remaining uncertainty and revalidation

- Official public page corroborates conventions and holiday notes, not independently retrieved dynamic MNQ rows. Original XLSX evidence supplied by owner, not signed; exact hashes and row references recorded. No overlapping contradictions observed; no claim of complete annual calendar or actual exchange status.
- Future schedules subject to change. CME advises holiday schedules typically finalized roughly two weeks before holidays; re-download product-specific schedule before affected use (especially New Year's, as review is more than two weeks before Jan 1), immediately before relevant B08 provider checks and after CME amendments. Recheck Christmas as well. Capture source URL, export date/zone, product, date range, hash, transitions and review/approval record. If unavailable/contradictory/expired, conservative fallback; no new permission.
- Product-level evidence does not determine exact provider symbol, expiry or active contract. Verify contract mapping, lifecycle and expiration separately at accepted gate; no ProjectX access here. No permission past contract expiry.
- Exact holiday-clipped candle support and provider reference boundary/shape are not established by calendar; verify synthetic implementation and authorized same-cutoff comparisons. Holiday trade-date versus strategy previous-day/overnight semantics must preserve owner-defined definitions; if unresolved, affected contextual level unavailable.
- No new closure permissions or optional omission exception approved; owner/coordinator must explicitly review exact scopes before any config change. Existing accepted A05 policy supersedes older remediation descriptions of earlier experimental closure use. No actual Windows acceptance or A07 verification attempted.

## 8. Recommended implementation handoff

Coordinator review this draft and approve or reject each candidate for specific purpose and exact contract under A05 D1; maintain historical/live separation. After A07 accepted baseline, existing B02 implementation owner can incorporate separately approved metadata/intervals, canonical holiday-clipped candle validation and synthetic CAL01–CAL12 without altering SNR formula, freshness, seed separation, or strategy definitions. B08 uses final coordinator-approved MVP1 checkpoint and applicable calendar, not this documentation commit as runtime proof. Revalidate calendar and rollover under D07. No new phase or task. No modifications to trade-alerts, ProjectX, Topstep, A07, main or checklist.

Coordinator handoff: B02/B08 D5 — evidence review complete; draft documentation only, pending coordinator review/owner permission. Eight MNQ exports, 24 observations/18 dates, six duplicate observations and zero conflicts; all four UTC candidates match. Thanksgiving PREOPEN no matching, not CLOSED. Existing seed candidates inactive; zero permission changes. Local source/zone arithmetic passed; repository synthetic requirements proposed, not run. Future holiday recheck, contract binding and approved integration/holiday candle validation remain. B02 and B08 overall remain open. See draft PR for exact checkpoint.
