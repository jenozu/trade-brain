---
type: strategy
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Original Signed SNR

Original user-confirmed signal-to-noise indicator, not support/resistance. Historical chat exports end with the user asking to change +1.0/-1.0 to +1.25/-1.25; recovered Pine v5 uses close minus close[lookback] divided by ta.atr(lookback), default 14. See [[Original Strategy Sources]].

`SNR[t] = (Close[t] - Close[t-14]) / Wilder ATR(14)[t]`

TR is max(high-low, abs(high-prevClose), abs(low-prevClose)); first TR is high-low; seed mean of first 14 TRs then RMA alpha 1/14. First valid SNR requires 15 candles; zero ATR, insufficient history or unresolved gaps are unavailable, not zero. No rounding before strict classification:
- bullish > +1.25; bearish < -1.25; neutral inclusive [-1.25,+1.25].
- 1m, 5m, 15m, 30m, 1h, 4h; completed and provisional separate.
- Readings measure directional momentum, not structural bias, entry or reversal by themselves. Strong readings can reflect exhaustion.

Legacy [src/snr.py](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/snr.py) uses absolute net / rolling-mean ATR and efficiency, separate direction and configurable lookback (default 5); preserve research behavior. Historical composite ±1.4 and other indicators are not this formula; do not adopt thresholds without owner review.

Engineering additions in [signed SNR handoff](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/docs/LIVE_FIRST_SIGNED_SNR.md): change = current minus prior; slope = (current minus three bars back)/3; descriptive alignment across 1m/5m/15m and 30m/1h/4h. Mixed directions are mixed, missing is explicit, not a new eligibility gate. Original Pine had no slope/alignment. Exact contract, receive-time cutoff, unknown-gap blocking and immutable completed history apply. [Implementation](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/signed_snr.py); [Pine diagnostic](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/docs/signed_snr_reference.pine). See [[SNR Verification Findings]]; do not certify full parity.
