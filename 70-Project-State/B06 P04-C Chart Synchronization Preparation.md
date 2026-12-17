# B06 / P04-C — Chart Synchronization Preparation

Date: 2026-12-16 ET. **Preparation only; B06 unchecked.** Proposal for coordinator/owner review, not permission to implement, connect, install, plot or trade. No app/extension changes, live provider access, credential changes, chart operations, recordings, merges or competing A07/B02 edits. No new phases or gates.

## 1. Evidence and exact checkpoints

Authenticated GitHub metadata independently confirmed all three repositories private, readable and writable by the connection. Trade Brain main at preparation: `bb77ad10d16ece7107ac7f5356721c3f57aed813`. No equivalent B06 document in its project-state tree or equivalent open PR (open PRs 3 B08, 4 calendar, 5 C01); dedicated branch from this pin. Topstep default branch is NOT the accepted extension baseline.

| Dependency | Exact SHA | Disposition |
|---|---|---|
| trade-alerts PR37 | 6c89036d588ed687855ccd410a5e486c4ebafdb4 | accepted input |
| PR38 | 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d | accepted input |
| PR39 | 0afd8abf5f3821d9bc30188ded3216f6a2590318 | accepted input |
| PR40 | 9e12f920178d48b329b2da3c0483513862dca47d | accepted runtime; inspected source and handoff |
| PR42 | 72fb28978a290a6a6e00ddf96680ca694eb92473 | accepted security input |
| PR43 A07 | 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b | latest observed open draft, unmerged; not accepted; replaces assignment observation 0cca0aca |
| topstep PR1 | f5f2e574d7363b8662174d388388f910038c81ca | P03 v0.3.1 accepted scoped desktop |
| topstep PR2 | 1976ca0e516a7fd4f97af50905958abb4e7aebb7 | P04 offline accepted |
| topstep PR3 | 05bb8e4c21dbd95f15041f849e347b095ee74309 | mandatory security-hardened P04 successor; inspected code |
| Trade Brain PR3 | 47f1f558bbca379e64410be3bcb7d6250726d0d8 | B08 preparation/eight decisions accepted; actual checks outstanding |
| Trade Brain PR4 | 96b2757ff7a977439ec4c6b1588b06bd8767b4f8 | calendar evidence accepted; activation not authorized |

Sources: [checklist](https://github.com/jenozu/trade-brain/blob/bb77ad10d16ece7107ac7f5356721c3f57aed813/70-Project-State/Master%20Completion%20Checklist.md), [milestones](https://github.com/jenozu/trade-brain/blob/main/70-Project-State/MVP%20Release%20Milestones.md), [Topstep status](https://github.com/jenozu/trade-brain/blob/main/70-Project-State/TopstepX%20Integration%20Status.md), [A06](https://github.com/jenozu/trade-brain/blob/main/70-Project-State/A06%20Security%20Remediation.md), [P03 evidence](https://github.com/jenozu/topstep/pull/1#issuecomment-7788867363), [P04 handoff](https://github.com/jenozu/topstep/blob/1976ca0e516a7fd4f97af50905958abb4e7aebb7/docs/P04_CONTEXTUAL_SYNC_HANDOFF.md), [PR40 handoff](https://github.com/jenozu/trade-alerts/blob/9e12f920178d48b329b2da3c0483513862dca47d/docs/CONTEXTUAL_RUNTIME_P04_HANDOFF.md), [A07 handoff](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/docs/A07_COMBINED_INTEGRATION.md), [B08 procedure](https://github.com/jenozu/trade-brain/blob/47f1f558bbca379e64410be3bcb7d6250726d0d8/70-Project-State/B08%20Windows%20Acceptance%20Preparation.md), [calendar PR](https://github.com/jenozu/trade-brain/pull/4).

Independent observations: PR43 metadata and exact-head hosted runs retrieved: eight successful (security regression 49952665101, independent levels 49952665341, dashboard 49952664964, contextual publication 49952665307, SNR 49952665098, analysis engine 49952665251, journal 49952664974, Barchart regression 49952665105), six in progress (integrated app 49952665215, storage 49952665091, analytics 49952665133, coach 49952664844, dashboard feature integration 49952664962, contracts 49952664948), one skipped history scan 49952665157. Not all green; snapshot of status, not a prediction. A07 agent reports 1270 passed/1 skipped Python, 14 Playwright, local Windows and browser integration passed; not independently executed here. P03 official evidence read: owner-confirmed 12/12, 78 original IDs preserved, 11 synthetic lines created/cleared, zero remaining, P03 disabled, MNQH27 single practice chart. No independent desktop rerun. P04/PR3 acceptance is recorded in checklist/A06 (80 Node tests at successor per A06); tests inspected, not run here. A07 ancestry claims in its handoff are agent-reported; coordinator owns exact final ancestry verification.

## 2. Reuse inventory

| Area | Status | Evidence / future work |
|---|---|---|
| Independent session extrema, significant canonical selection | Accepted PR38/40 | `src/contextual_publication.py` validates full exact 1m observed prefix, matching last bar, observation feed, readiness pair and stable drawing IDs. No seed-only context. |
| Atomic runtime + contextual sidecar | Accepted PR40; present A07 | `src/live_first_runtime.py` Publication lock, deep copies, original monotonic lease, updating and blocked state. A07 retains no-renewal guard. |
| Snapshot contract, signed SNR | Accepted PR39; present A07 | `src/live_contracts.py`, v1 schema, session-aligned 4h, six TFs; preserve canonical bundle/recording shape. |
| P03 drawing ownership | Accepted controlled practice | `p03/adapter.js`, `p03/panel.js`: original baseline digest, ownership marker/token/entity, pending before mutation, exact result set, single writer, restore/clear. Actual implementation synthetic-only, hard-coded MNQH27. |
| P04 Python projection | Accepted offline | `p04/contextual.py` + pinned PR39 validator; fixture wrapper, strict identity, clocks, readiness, exclusion, styles. Only synthetic/mock allowed; no real transport. |
| P04 mock reconciliation | Accepted offline | `p04/mock-sync.js`, `p04/mock-adapter.js`: mock dependencies, metadata-only journal, watermark, digest, final-value guard, mock invalidate/expire; not actual extension controller. |
| Security successor | Accepted PR3 | `docs/A06_SECURITY.md`, manifest audit, pinned workflows; preserve lineage, narrow scripting/storage + topstepx.com. |
| Browser seam | Offline tested | `tests/browser/p04-extension-check.js` fake-page MV3 serialization; not proof of live P04 activation. |
| Missing | Blocking | Absolute producer lease, contextual-current contract, transport/provenance, instance/ordering/invalidation metadata, minimized live projection, actual chart identity mapping, real controller integration, performance evidence. |
| Unresolved | Technical | Exact supported identity evidence from chart without account/order access; calendar parity/closure authority; safe clock handling; consumer validation of projected minimized shape; restart/final-state recovery. |
| Owner authorization | Outstanding | Interaction/transport/permission choice, persistence boundary, scoped practice/provider checks per B08; unattended behavior not approved. |

## 3. Producer/consumer contract comparison (source-verified)

PR40 `src/live_first_runtime.py:111–136`, `src/live_first_app.py:129–138`; A07 `src/live_first_runtime.py:238–265,333–357,395–431`, `src/live_first_app.py:137–146`. A07 `src/live_contracts.py:471–487,582–604`; `src/contextual_publication.py:11–72`. Consumer PR3 `p04/contextual.py:38–87,202–230`, `p04/mock-sync.js:16–61,74–167`. These exact files were read via connector; source claims limited to inspected paths.

| Field / rule | Producer today | Consumer today / delta |
|---|---|---|
| Snapshot identity | bundle.snapshot.snapshot_id, session_id | matches sidecar exactly |
| Instrument | snapshot.instrument: symbol, contract_id, contract_name, rollover_id, tick_size, data_source, metadata_verified etc.; namespace derived | exact independently expected instrument, MNQ quarter and ProjectX ID/name equality; .25 tick |
| Session | session_id, session_et.trading_date, sidecar trading_date/previous_rth_date | exact scope, four readiness windows |
| Sequence/revision/supersession | **already present** in canonical snapshot and validator (sequence, revision, supersedes_id) | P04 uses these; A07 handoff's 'no sequence/revision' refers to missing publication/response layer, not canonical snapshot. Verify actual emission continuity, do not duplicate strategy sequence or pretend global sequence exists. |
| Provider receipt | display.contextual_levels.market_feed.last_received_utc; equal display.provider_feed; last candle own received_at_utc | exact original clocks; strategy-gated snapshot.feed not a substitute |
| Completed candle | snapshot.last_completed_candle.close_utc, sidecar.last_completed_utc | require equality, observed completed age and bound; no provisional substitution |
| Provider expiry | top-level provider_expires_utc in live; null in synthetic/mock actual app | P04 fixture injects explicit original deadline; production must not use fixture metadata |
| Completed expiry | close_utc + validated max_completed_age_seconds, sidecar and snapshot bound agree | derive exactly or expose equivalent bound; equality expired at consumer even though existing server completed age uses > |
| Original server lease | internal 20s monotonic; no absolute lease/publication wall time exposed | mandatory issued_at_utc and lease_expires_utc missing in both PR40/A07 |
| Response time/expiry | no explicit response metadata; no-store JSON | mandatory response_at_utc, response_expires_utc; response cannot extend original bounds |
| Currentness | ready or warming_up_or_degraded, plus updating/blocked/expired; sidecar.fresh, observation feed | fixture requires status=current and synthetic/mock; DO NOT equate warming_up_or_degraded with stale OR always current; require independently eligible sidecar + actual source freshness, validated atomic scope, original bounds; no analysis gate |
| Drawings | sidecar entries category + level + drawing; structural_unavailable, readiness; canonical active IDs | same canonical ID, horizontal only; developing/final status and styles; no re-ranking |
| Trust | no authenticated publication/response | plain digest not provenance; fixture source string not trust |
| Invalidation | runtime block clears bundle, updating marks old envelope; no consumer revocation stream | add instance-scoped monotonic publication/invalidation watermark; reject delayed old responses; no unattended listener |
| Raw data | full /api/state includes candles and strategy snapshot | not an appropriate extension endpoint; validate full envelope in producer then expose minimized projection |

Critical detail: P04 Python validates full snapshot and sidecar before projecting; its mock JS controller expects `payload.source='synthetic'`. P03 adapter hardcodes `MNQH27` and synthetic input. Production integration requires an explicit authorized, separately versioned source/context seam; do not just change strings or call mock code as a live controller. P04's mock expire()/invalidate() can clear via verified ownership; B08 does not authorize automatic clear on real charts. Sidecar freshness alone does not establish wall-clock liveness.

## 4. Smallest producer correction

Within existing B02 ownership, add metadata beside the atomic bundle (never change recorded canonical bundle to carry ephemeral response metadata). Capture UTC issued time and monotonic time under the same lock when a newly validated publication is committed. Store immutable original absolute lease deadline = issued UTC + configured original lease; retain original monotonic deadline as independent producer guard. Any forward/backward wall-clock discontinuity, unknown clock health or invalid timestamp fails closed; response cannot lengthen either bound. Retained, updating, historical, import, heartbeat and repeated GET paths never renew the publication. If runtime computes a genuinely new snapshot with new causal evidence, issue a distinct ordered publication; same snapshot cannot get a new lease. Verify producer expiry and completed bound before issuing AND at serving/permit time. Use strict now < all deadlines, including equality rejection; floor milliseconds at serialization. Timestamp response once during current-state validation. Define response expiry no later than original lease, original provider and completed deadlines; any shorter response bound is also binding. No 20s-to-30s extension to meet UX. Distinguish premarket result clock from drawing publication clock.

Proposed process-level stream: random instance_id generated at startup, monotonically increasing publication_event_seq on each committed current publication or invalidation (not GET/heartbeat). Canonical snapshot sequence/revision/supersedes remain authoritative within canonical session. Currentness includes explicit context_current flag and reason, tied to same event. Invalidation increments event sequence, latches invalid state; reject stale response after observed invalidation, even if otherwise unexpired. If a new canonical session or rollover occurs, enforce explicit inspection/rebind rather than comparing unrelated canonical sequences. Changed instance requires explicit pairing/inspection, never trust reset counters. Producer timestamps must be sourced only from the validated original publication and original provider metadata, never from import, local receipt, wall clock at GET, max age guessed by consumer, old analysis or heartbeat. Completed deadline calculation uses original close and validated actual bound only. A07 currently lacks these transport metadata fields; leave PR43 unchanged.

Effective mutation deadline = min(original server lease, original provider expiry, original completed expiry, response expiry, any prior shorter accepted deadline for the same publication). Use a monotonic countdown bounded by authenticated UTC expiry on the client; if clock uncertainty, suspend/reload, time rollback or expiration occurs stop; do not recover via a local clock reset. At mutation boundary verify producer currentness with a fresh authenticated response (see §5/6); if superseded, invalidated or transport unavailable no new mutation. No distributed protocol can eliminate an unseen invalidation race instantaneously: minimize by rechecking immediately before transaction, each possible awaited mutation boundary, stop on observed invalidation and verify after; never claim atomic chart/provider state across processes. Do not hold producer lock across browser work or grant unbounded authorization.

## 5. Trust model / proposed MVP1 transport

Threats: hostile webpage/origin; local process probing port, request forgery or DNS rebinding; tampered/replayed JSON, historical exports, cross-instance/session/contract, stale response in flight; malicious chart/page-returned data, compromised ownership storage, clock rollback, partial mutation. Assumption: trusted owner Windows account, verified installed application/extension, uncompromised OS/browser. An attacker with same-user code execution able to read process memory or modify installed code is not fully defeated by loopback or signatures. No claim of production security before review/test.

| Option | UX | Security / failure tradeoff | Assessment |
|---|---|---|---|
| A explicit export/import | Export + paste/select/import + apply; transient in-memory after transfer | No added host permission if owner pastes into extension-owned UI. Signed envelope with manually pinned public key; clipboard history/temp file may retain price data, expiry during clicks, no immediate knowledge of unseen invalidation/restart, replay needs watermark + challenge. File import may persist unintentionally. No programmatic clipboard permission needed. | Least network surface; manual fallback only if currentness cannot be rechecked. Do not treat detached signed file as live mutation authority under strict invalidation requirement. |
| B owner-initiated authenticated loopback | Open extension, Inspect and explicit Sync; one deliberate refresh action per attempt after pairing | Read-only narrowly scoped route on 127.0.0.1, exact extension-origin/request validation, auth, nonce and binding; no broad endpoint or polling. In-memory payload; currentness check close to mutation. New narrow host permission and authentication/pairing review required. | **Recommended for MVP1**, contingent on owner approval; small local-only transport meets usability better than clipboard with 20s original lease. |
| C native messaging | Install/register native host + extension; explicit sync | OS allowlisted extension ID, stdio, host identity/pairing; no HTTP port; installer/registry/permissions/version/update complexity. | Consider only if loopback not acceptable/securely achievable; no implementation now. |

Recommended B: extension-owned popup initiates requests; never chart MAIN world. No new general-purpose local API exposure: dedicated projection-only listener/route, exact loopback host/port, no 0.0.0.0, remote relay, DNS hostnames, LAN, redirect, wildcard CORS, credentials in URL or query string. If separate listener, isolate it from dashboard/workspace routes; if same server, prove origin and route restrictions for all other paths (existing /api/state must not be granted to extension). Validate Host (exact literal loopback and port), exact chrome-extension origin/extension ID where supplied, method, content type, size, schema, nonce and authentication; reject absent/wrong origin when required, preflight only narrow configured origin and headers; CORS alone is not authentication; browser host permissions may bypass ordinary CORS so verify actual MV3 behavior with mock browser. Reject redirects and arbitrary URLs. Use POST for challenge/request, no state-changing producer endpoints. Request rate/size limits and one outstanding operation. Dedicated listener stops with app; no new remote networking. Future permission proposal: single exact loopback host pattern limited as browser actually supports (Chrome match patterns may not restrict ports; enforce port/path in code and listener), no broad host, tabs, nativeMessaging, clipboard, webRequest or new background scheduler. If precise manifest constraint impossible, document residual scope and owner acceptance or choose alternate transport. Existing scripting/storage and topstepx.com remain unchanged.

Provenance proposal: one-time owner-assisted pairing using app-displayed short-lived high-entropy pairing secret entered only in extension UI; exchange challenge, confirm pinned producer public-key fingerprint via separate trusted local UI, bind exact extension ID/instance and allowed purpose. Use approved standard signature scheme, e.g. ECDSA P-256/SHA-256 with explicitly specified canonical bytes and WebCrypto compatible signature encoding (test interoperability; no custom crypto). Producer private key ephemeral, in process memory only; extension stores public key and instance in session memory, not a long-lived secret. Pairing secret single-use, expire/rate limit, never log or send to page; optionally derive short-lived scoped request authenticator with standard library using pairing channel and bind requests to nonce; exact implementation to be reviewed. An authenticated local interface with ephemeral per-session bearer capability plus authenticated signed replies is a practical alternative to signature-only export (bearer scoped to projection, in-memory, revocation on stop/restart); never embed credentials in code, browser page or payload. No claim ordinary HTTP authenticates server; pinned verification key and challenge-bound signed responses do. Pairing exchange must prove secret possession without disclosing reusable credentials to an impostor listener; e.g. challenge-response MAC over both nonces, public key, instance and extension ID, plus owner fingerprint confirmation. Fail closed on auth, key/instance mismatch, revoked/expired session, reused nonce, unknown schema, changed executable/extension trust or malformed signature. No TOFU from arbitrary downloaded JSON. Do not accept a digest as a signature. On restart or extension popup session loss require explicit re-pairing or reviewed nonsecret key/session restoration; never clear ownership journal to re-pair. No persistent secrets proposed. Native messaging can avoid HTTP-specific threats but still needs producer identity and freshness.

Owner interaction: start local assistant, connect authorized read-only feed, wait for independent context; refresh analysis when desired. Open approved practice chart, explicit Inspect + one Sync per current attempt, confirm target and enabled categories. Application calculates automatically; extension does not trade. Context plot can precede analysis result during SNR warmup. Automatic calculation is allowed in design; automatic refresh/poll, unsolicited sync, unattended mutations and stale auto-clear are not approved. A failed request reports reason, no retry until owner initiates a new attempt. Manual visual markup remains fallback, not automatic plot acceptance.

## 6. Proposed minimal interface — not a schema change yet

Producer performs existing full P04 projection checks locally using accepted validator and current canonical sidecar; reconcile final PR39 validator with P04 pin, including session-aligned 4h and shortened final bars. Do not ship full state/bundle/analysis or raw candle OHLCV. Retain existing P04 projected fields and strict JS validation; add a versioned authenticated wrapper, not a duplicate price-calculation module. For browser-side independent verification, preserve only identity, clock, readiness and drawing facts required for validation; producer-side full canonical validation remains mandatory; extension cannot recalculate candle extrema without raw data, which is deliberately excluded. Document this trust boundary and test equivalent projection using synthetic shared fixtures. Do not merely relabel `synthetic` as live; separate test and current-prod modes, permit only signed eligible origin. Names below proposed, existing P04 fields preserved where possible.

| Section | Fields / semantics |
|---|---|
| Request | version, purpose=contextual_sync or currentness_check, fresh random nonce, expected exact contract/session/rollover identity, paired instance and extension identity; no account credentials, prices or orders |
| Signed envelope | schema_version, purpose=current_contextual_projection (not historical), issuer/key_id, instance_id, publication_event_seq, request_nonce, audience, context_current and reason code, meta, response, payload, states, readiness summary, unavailable, unsupported_zones, signature |
| meta (P04 existing) | snapshot_id, session_id, contract_id, contract, symbol, namespace, data_source, metadata_verified, rollover_id, trading_date, asOf, analysisAt, sequence, revision, supersedes_id, issuedAt, providerObservedAt, completedAt, providerExpiresAt, serverLeaseExpiresAt, completedExpiresAt, originalExpiresAt, digest |
| response (P04 existing) | at, expiresAt (epoch ms; authenticated, bounded by all original deadlines); original UTC clocks mapped exactly |
| payload (P04 existing shape) | version, source (new reviewed live discriminator; synthetic forbidden in real current mode), contract, issuedAt, expiresAt, lines: id, category, label, price, color, width, style; exact tick, allowlisted styles/labels, bounded line count (P04 <=100), finite positive prices |
| states/readiness | keyed by canonical ID lifecycle; each session window start/end, expected/observed/missing counts, status/reason and necessary first missing timestamp; structural_unavailable; unavailable categories; unsupported zone IDs only |
| noncurrent response | signed status, event seq, instance, nonce, reason, response timestamp, no drawing payload; latch observed invalidation; do not permit new mutation |
| currentness permit | signed challenge-bound response matching same publication, digest, scope, currentness and original expiry; if newer or unavailable, reject and request new explicit Sync; no reusable permit |

Canonical encoding: define deterministic canonical JSON (e.g. RFC 8785 or explicitly pinned equivalent), reject duplicate keys, unknown fields/versions, ambiguous number representations, nonfinite and excessive nesting/length; verify exact bytes or canonical encoding across Python/JS golden vectors. Sign all semantic fields including nonce, audience, instance, times, original expiry, event watermark and projection; signature excluded only from signed bytes. Digest useful for integrity/equality and journal fingerprint, not auth. Validate request nonce once, response arrival not future, exact audience, no stale/blocked/superseded event, canonical sequence chain (P04 rejects unknown revision parent; first bind must use valid revision 0 or explicitly reviewed recovery preserving lineage). Do not accept historical/manual/reconstructed input even if signed by an export feature; signing route only receives current validated runtime state. Reject same snapshot with changed metadata/projection, and never lengthen prior shorter expiry. Fail closed if producer and consumer schema or calendar disagree.

Sequence (all proposed, no network activated):

```mermaid
sequenceDiagram
    participant U as Owner
    participant A as Windows assistant
    participant E as Extension popup
    participant C as Approved practice chart
    U->>A: Start and explicitly refresh analysis
    A->>A: Validate observed context; atomic publish + original clocks
    U->>E: Inspect approved chart
    E->>C: Read-only identity and original ID baseline
    U->>E: Sync now (after pairing)
    E->>A: Authenticated nonce + expected identity
    A-->>E: Signed minimal current projection or unavailable
    E->>E: Validate signature, clocks, identity, revision, plan
    E->>A: Recheck currentness of same publication
    A-->>E: Bound fresh response or reject
    E->>E: Acquire writer; recheck generation and journal; pending
    E->>C: Reconcile verified owned horizontal lines only
    C-->>E: Exact result IDs / ownership
    E->>E: Verify, commit journal, report current or stopped
```

Acquire single writer before final permit/currentness check where practical; keep lock through verified commit. Recheck generation and expiry immediately before each mutation and after awaits. No chart-side credentials, signature keys, raw snapshot or arbitrary JS strings. Pass only validated drawing plan via existing JSON serialization seam.

## 7. Identity, content and calendar

Binding must independently establish provider namespace ProjectX; symbol MNQ; exact provider ID and quarterly name (consumer's existing ProjectX mapping CON.F.US.MNQ.<quarter> with matching MNQ[HMUZ]YY); rollover ID; canonical session ID and trading date; selected chart symbol, exact contract mapping and chart generation; original browser tab/frame and approved single practice chart. Producer supplies authoritative provider metadata, extension independently verifies chart mapping from read-only approved chart metadata (not trusting publication or label alone); owner practice attestation plus approved scope, no account identifiers or brokerage APIs. P03 proved only MNQH27 chart label and scoped owner attestation, not full mapping. Determine actual read-only mapping at authorized practice stage; if impossible/ambiguous leave unavailable/manual fallback. Do not infer from continuous ticker, active month, date alone, old tab, string normalization or price. Never send an old publication into newly active contract. Rollover tests synthetic per B08 D7; actual rollover separately tracked, no broadening to funded/multiple charts. On tab/frame/generation change block and require explicit inspection/restore with verified baseline.

Exactly eight session lines: PDH/PDL, London H/L, overnight H/L, premarket H/L. Use current approved session configuration and upstream readiness, not independent extension session heuristics. Canonical selected significant support/resistance/liquidity horizontal lines only; no new levels, rankings, strategy inference or zone conversion. Validate active drawing ID against canonical level association, exact .25 increment, category, source, available_at <= cutoff, developing/final states; preserve stable ID through update/finalization and frozen final value within session. Missing windows remain unavailable, no zero-price placeholders; if one pair missing other fresh pairs eligible. Unsupported zones explicitly excluded, no conversion to midpoints. Category selection removes/restores only verified owned lines on an explicit fresh action. No SNR or full strategy dependency for independently current context. Historical report never plot authority.

Calendar: B02/B08 D5 verified PR4 evidence, not implemented or closure-authorized; do not assume weekdays alone determine prior RTH date. P04 projection contains explicit date/window checks (America/New_York); review compatibility of prior RTH date, expected counts, shortened sessions and DST with B02 accepted exact calendar, not invent new holiday logic. Reuse A05 conservative regular closure, zero unexplained omissions, disabled ATR-only exception; future Christmas/New Year revalidation and exact contract/effective scopes, separate owner closure permission required. Until valid coverage, affected levels unavailable, no fabricated bars. Calendar changes stay with B02, not this branch.

## 8. Drawing lifecycle and recovery

States (conceptual, reuse current codes): unpaired/unavailable -> paired -> read-only inspected -> eligible -> pending -> verified current. Any wrong identity/invalid signature/expiry/disconnect/unknown transport -> noncurrent, no publication-authorized mutation. Any partial/unknown result -> stopped/pending, no automatic retry or guessed deletion. Original P03 baseline exact ID-set digest and verified ownership token/entity/registry are authoritative; no adoption by label, price, style. Keep metadata-only registry and event watermark (instance/key fingerprint, IDs, scope, deadline and projection fingerprint; no prices), bounded entries. Explicit category toggle, refresh or update in place only with fresh current publication and identical verified scope; repeated publication idempotent, no duplicate creation. Persist pending BEFORE first mutation and verify exact returned IDs and token continuity plus unchanged user baseline before committing. Failures after pending retain pending; failure after expiry report noncurrent even if shapes remain, no new updates/removals based on expired data. Owner-initiated Clear of known owned drawings uses independent ownership proof, not expired publication; no create/update. Explicit Restore only after valid fresh permit and verified reload baseline per accepted P03/P04 recovery, no storage reset. If ownership cannot be established, stop, leave residual shapes and report. Completed-level price consistency guard currently in-memory in P04; across reload require producer canonical validated final values and fresh reinspection, not persistent prices; verify this safety in B07, if can't establish do not update.

## 9. Security / privacy constraints

Maintain A06 PR42 and Topstep PR3. No actual brokerage orders, account operations, position data, provider credentials, raw history, other tabs, remote services or chart APIs outside approved drawing operations. Existing MAIN-world execution is privileged; treat page response untrusted, allowlisted methods/parameters only, never evaluate arbitrary code or expose pairing secrets. No raw price persistence, localStorage/clipboard/temp-files/logs/CI artifacts with real data. Existing metadata-only journal persists only ownership and watermark; public key pin if later persisted requires owner decision; recommend ephemeral pairing. Diagnostic logs sanitized statuses/counts/latencies/booleans only, no price, account/tab URL secrets, raw payload or tokens. Keep recording disabled. No legacy VPS, Telegram, Barchart or paid infrastructure. Preserve A06 immutable workflow pins/minimum read-only token/nonpersisting checkout, quarantined workflow and administrative disablement; no CI changes here. Provider licensing/transfer rights must remain within approved local use, no external data forwarding. Existing scope residual risks and D4 release reproducibility tasks remain; no new gates.

## 10. Acceptance matrix (planned, not executed)

S = synthetic deterministic contract tests; M = mocked browser + adapter, no provider/chart; P = actual separately authorized single practice-chart checks (B08 S6/S7 where applicable; provider-dependent S3/S4 separate). Every rejected case: zero unauthorized mutations, no current status, no original ID damage. Synthetic fixture prices only. Tests already exist for offline P04; reuse rather than replace; new auth/transport/currentness tests necessary. No actual live tests in B06 preparation.

| ID | Case | Stage | Expected |
|---|---|---|---|
| C01 | valid fresh publication | S/M/P | exact signed current, independently eligible lines |
| C02 | missing lease / null / future issue | S/M | reject, no synthesized timestamp |
| C03 | provider expiry incl equality | S/M/P | reject old publication |
| C04 | completed-candle expiry incl equality | S/M | reject even if receipt fresh |
| C05 | response expiry / earlier accepted bound | S/M/P | reject; no renewal |
| C06 | wrong instrument / namespace | S/M | no chart access/mutation |
| C07 | wrong provider ID/quarter | S/M/P (read-only mismatch, if separately approved) | reject |
| C08 | wrong rollover | S/M | reject prior contract |
| C09 | wrong session/trading date | S/M | reject |
| C10 | sidecar missing, invalid, stale, inconsistent | S/M | no projection; currentness false |
| C11 | unsupported schema / duplicate key / oversize | S/M | strict parse failure |
| C12 | holiday shortened/DST / missing bars / 4h contract | S/M | exact B02 approved semantics, unavailable otherwise |
| O01 | repeated identical publication | S/M/P | zero duplicate creates, original expiry unchanged |
| O02 | out-of-order revision / missing parent / fork | S/M | reject |
| O03 | replay historical / manual / reconstructed | S/M | no signing or current mutation |
| O04 | modified payload/signature/digest | S/M | reject |
| O05 | untrusted producer / fake local server / wrong key | S/M | no trust establishment |
| O06 | changed app instance or extension scope | S/M/P | reject until explicit re-pair + inspect |
| O07 | attempted deadline extension / heartbeat | S/M | immutable original bound |
| O08 | invalidation then delayed response | S/M | event watermark blocks resurrection |
| O09 | nonce reuse, wrong audience, stale permit, clock rollback | S/M | reject; no clock-based renewal |
| O10 | wrong origin/Host/method, CORS, redirect, unauthorized local request | S/M | reject, no raw route exposure |
| D01 | eight session levels | S/M/P | tick-exact paired canonical IDs |
| D02 | eligible structural lines | S/M/P | only upstream selected active horizontal IDs |
| D03 | SNR warmup / full analysis unavailable | S/M/P | independent eligible context only |
| D04 | developing -> completed | S/M/P | same ID, style change, final freeze |
| D05 | idempotent refresh | S/M/P | unchanged exact counts |
| D06 | in-place update | S/M/P | same entity/token |
| D07 | category visibility remove/restore | S/M/P | only owned, explicit fresh authority |
| D08 | unavailable level/pair | S/M/P | missing pair excluded, unaffected valid pairs stay |
| D09 | unsupported zones | S/M | no price synthesis |
| D10 | original drawings preservation | S/M/P | original ID-set digest and visual check unchanged |
| F01 | application restart | S/M/P | no old authority; re-pair/inspect |
| F02 | browser reload | S/M/P | pending/ownership recovery, fresh explicit restore |
| F03 | generation/tab/frame change | S/M/P | stop/rebind via verified baseline |
| F04 | feed disconnection | S/M/P | current suppressed; stale shapes may remain |
| F05 | network interruption | S/M/P (B08 D8 owner controlled) | stop, no renewal; verified recovery |
| F06 | stale data | S/M/P | no further mutation from expired payload; separate clear allowed |
| F07 | contract rollover | S/M | synthetic old/new identity separation; real separately tracked |
| F08 | partial mutation/timeout | S/M | pending retained, no automatic retry |
| F09 | pending journal recovery | S/M/P (safe preplanned procedure, no deliberate damage) | exact original baseline, explicit restore or stop |
| F10 | writer contention | S/M | single writer, other attempt rejected |
| F11 | ownership mismatch / user baseline drift | S/M | no guessed deletion |
| F12 | invalid/unavailable transport | S/M/P | no current authority, explicit retry only |
| F13 | expiry during awaited mutation / post-verify | S/M | stop subsequent calls, noncurrent, pending/clear rules |
| F14 | no data persistence or brokerage/network scope breach | S/M/P | manifest, network observation, storage inspection, redacted logs; no exhaustive network claim |

Existing test names inspected: `p04/test_contextual.py` all-eight warmup, developing/final, unavailable, selected structure/zone, shortened session 4h, deadlines, historical origin, malformed/stale; `tests/p04-sync.test.js` repeated/finalization, category, expiry/no resurrection, disconnect, ordering, final values, wrong contract, rollover, interrupted transaction, storage failure, ownership uncertainty, writer, malformed plan, derived adapter and Python projection. Browser regression `tests/browser/p04-extension-check.js` identified; review complete suite at implementation. No test pass count generated by this assignment.

## 11. Performance measurement (B08 D3)

5 cold starts (B08 existing requirement), 30 warm refresh attempts, 20 plotting attempts; warm samples after all six TFs ready and one completed refresh (separate independent-warmup correctness tests). Record owner click-to-result and click-to-plot separately; warm total click -> last verified drawing AND result available if later, with explicit sync click/human delay included and separate breakdown. p50, nearest-rank p95, max, attempted/successful, errors/timeouts/stale-withheld counts, denominator all attempts; p95 19th sorted successful of 20 if all succeed, 29th of 30 if all succeed. Do not silently omit failure timing or claim pass with unestablished target. Zero safety failures across all stages. Warm total p95 <=30s target, not measured. Original lease is 20s at publication; no extension for UX. Use a single monotonic click-to-confirm measurement per client scenario or a calibrated shared trace; don't subtract unsynchronized process monotonic clocks. Redacted trace ID, durations, statuses, counts only.

| Phase | Existing metadata | Future instrumentation |
|---|---|---|
| Producer compute | bundle.processing_ms; display.contextual_processing_ms, analysis_at_utc/as_of_utc | publication commit monotonic duration and separate contextual readiness time; original issued/deadline clocks |
| Serialization | none established | projection validation and signing/serialization durations |
| Transfer | none | client request RTT and bytes, challenge/permit RTT separately |
| Consumer validation | none | signature/identity/clock/plan validation duration |
| Reconciliation | P03 counts, P04 result status | lock wait, transaction start/end, per-operation timing aggregate |
| Last drawing verification | exact ID-set/ownership result | confirmed timestamp and noncurrent failure status |
| Total warm | B08 plan only | click -> rendered report, click -> last confirmed drawing, total including owner transfer/action |

Optimize projection size, reuse validator, avoid unnecessary recompute and UI waits; never relax freshness, identity, lock, signature or ownership. If target cannot be met report shortfall; manual fallback not automatic acceptance.

## 12. Implementation sequence / file ownership (proposed, no delegation)

1. A07 accepted exact combined checkpoint (including PR37/38/39/40/42), then A08 registry reconciliation; no competing edits. Reinspect latest final source, schema and exact Topstep successor ancestry.
2. B01 owner timestamped refresh/historical presentation; B02 owner independent current contextual publication + accepted calendar implementation and existing closure approvals. Agree versioned producer/consumer seam first: producer owns `src/live_first_runtime.py` Publication, `src/live_first_app.py` serving, `src/contextual_publication.py` existing projection and focused tests; B02 integrates lease/currentness/event metadata and original expiry tests. Do not create competing B06 runtime branch until coordinator sequences ownership.
3. B03 report may run parallel with consumer synthetic work if shared snapshot contract stable; report is optional for independent context; never use report as draw authority.
4. After transport/permission decision and accepted baseline, isolate producer transport/provenance branch from accepted B02: proposed `feat/b06-contextual-producer-transport` (new narrowly scoped module/tests; agreed minimal app routing seam only); preserve raw-state route boundaries. Consumer branch `feat/b06-p04c-chart-sync` from **05bb8e4c21dbd95f15041f849e347b095ee74309** or coordinator-approved descendant, not default/P03 alone. Own p04 projection compatibility, new MV3 popup/controller glue, auth boundary, manifest only if approved, tests; keep P03 accepted baseline separately reproducible. No duplicate drawing engine. Shared synthetic schema/fixtures frozen by coordinator, producer/consumer independent after agreement. No actual permission changes or transport implementation now.
5. Validate full synthetic producer/consumer cross-language fixtures, auth negative, same original deadlines, independent warmup, calendar, real mocked MV3; exact-head CI, A06 regressions. Reconcile only approved branches.
6. B06 authorized single-practice application-to-extension acceptance within existing B08 scopes, following applicable B07 integrated safety prerequisites for actual chart work; coordinate B07 synthetic/negative verification before dangerous cases. B06 remains unchecked until applicable practice acceptance. B07 verifies integrated fail-closed/recovery/permissions, then final B08 at coordinator-approved MVP1 checkpoint with B01–B07, B09 review. No new gate or phase. Actual provider/chart tests require existing separate owner scopes, not this preparation.

## 13. Genuine owner decisions (proposals only)

| Decision | Recommendation | Consequence |
|---|---|---|
| Interaction | Inspect once per verified chart scope, explicit Sync now each attempt; independent automatic calculation | no unattended plotting; one deliberate action after pairing |
| Transport | B authenticated owner-triggered loopback | low friction, fresh status; new narrowly constrained local route/permission, review threat model; A manual fallback if not approved |
| Browser permission | approve only necessary local host pattern after exact scope review | Chrome host patterns may cover more ports than desired; enforce endpoint in code, reject broad access |
| Persistence | metadata-only existing ownership/watermark; ephemeral pairing, no prices/clipboard/temp file | may require pairing again after restart; no history leak |
| Actual testing | separate B08-authorized read-only feed and single practice chart scopes; no funded chart, no orders | required for actual B06/B07/B08 evidence, not authorized by this doc |
| Unattended behavior | defer; no polling, scheduled mutations or auto-clear | owner explicit refresh and clear; existing stale lines may remain visible |

Technical exact contract mapping, clock rules, schema negotiation, calendar implementation, baseline recovery are engineering issues to resolve by inspection/tests, not owner choices. Owner desire for automatic plotting does not grant permissions.

## 14. Readiness and remaining blockers

Before B06 implementation: accepted A07 and reconciled A08; accepted B04/B05 and mandatory PR3 lineage; agreed original immutable absolute lease + context-current publication/response and instance event ordering contract with B02 ownership; auth and local transport choice/permission/data persistence approved; versioned minimal schema/fixture and exact identity mapping design; reviewed B02 calendar applicability and unresolved closure activation; no A06 regression. Synthetic-only implementation may proceed in isolated branches only after coordinator authorization; actual mapping and practice evidence require applicable existing owner scopes. Do not mark B06 complete until producer+consumer exact-head synthetic/mock tests and scoped practice chart acceptance establish zero safety failures, original ID preservation, no unauthorized access, required B07/B08 sequencing. Performance evidence and all limitations recorded; no live/funded reliance or merge here.

Open items: A07 still draft/CI incomplete at observation; original lease missing; status/source mismatch and currentness contract; authenticated provenance/replay/instance event sequence; exact chart-provider mapping unproven; minimized projection and real controller not integrated; B02 calendar implementation/activation outstanding; owner transport/permission/test decisions outstanding. No implementation or tests executed; code inspection and repository/CI metadata only. No claim of universal numerical parity, live market data rights or profitability.

## Coordinator handoff

B06/P04-C preparation documented on isolated Trade Brain branch; B06 unchecked. Base bb77ad10d16ece7107ac7f5356721c3f57aed813; A07 inspected 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b draft; Topstep successor 05bb8e4c21dbd95f15041f849e347b095ee74309. Independently verified private access, source contract gaps and exact-head workflow status at observation; P03 desktop and A07 local results are reported evidence, no reruns. Recommend explicit authenticated loopback only subject to owner/coordinator decision, no actual transport. Next: coordinator review this draft, resolve B02 contract ownership and owner decisions after A07 acceptance; no merge or activation.
