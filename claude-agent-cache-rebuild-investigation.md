# Investigation: opencode `claude-agent` cache rebuilds and quota cost

Date: 2026-12-12 / 2026-12-13

## Goal

Find out whether using Claude models through opencode (the `claude-agent` provider, on a Claude **Pro** login) costs much more quota than using Claude Code directly. Along the way the cache-warmer plugin was improved, and a bigger problem turned up: unexplained full cache rebuilds. That problem is still open.

## Environment and paths

- Windows 11, PowerShell 5.1, Node 26 (`node:sqlite` works). Analysis scripts were `.cjs` files in the session scratchpad.
- Plugin: `C:\Users\Archi\.config\opencode\plugins\local-provider-usage\gui-experimental.cjs` (also `index.js`, `rpc.js`, `claude-usage.js`).
- Config: `C:\Users\Archi\.config\opencode\opencode.json`. Plugins loaded:
  - `./plugins/local-provider-usage`
  - `opencode-triage@1.4.3` with `{ autoHide: true, semanticMatching: true, ambientMinScore: 41 }`
  - `./plugins/triage-companion`
  - `./plugins/calm-timeline`
- Triage source: `C:\Users\Archi\.cache\opencode\npm\opencode-triage@1.4.3\1797097234941\node_modules\opencode-triage`. Relevant code: `src/router.ts` lines 291-340 and 656-670.
- opencode database (open read-only): `C:\Users\Archi\.local\share\opencode\opencode.db`
  - `session_message(id, session_id, type, seq, time_created, data)`. Types: `assistant`, `user`, `system`, `synthetic`, `idle`, `compaction`, `model-switched`.
  - Assistant `data` holds `model`, `tokens.{input,output,reasoning,cache.{read,write}}`, `time`, `finish`, and `native.rateLimit.unifiedWindows.{five_hour,seven_day}.utilization` (a fraction: 0.14 means 14%).
  - Other tables: `session_part` (tool calls), `session_v2` (directory).
- Claude Code logs: `C:\Users\Archi\.claude\projects\**\*.jsonl` (project dir `C--Users-Archi-Desktop-OpenCodeProjects-ejaj-bench`).
  - Records: `api-request` (fields `thread`, `keep`, `tail`, `cacheControl`, `params`), `api-request-shape`, `api-request-blob` (the actual messages sent), `derived-from` (`via: "fork"`), `forkedFrom`, `entrypoint` (`opencode` or `cli`).
- opencode log: `C:\Users\Archi\.local\share\opencode\log\opencode.log` ("location services booted/evicted/reloaded", "loading plugin" bursts, "Failed to drain Session").

## Plugin changes made

All pass `node --check`. None have been run in the app.

1. **Timer-lag compensation for the warmer.** Added `beat()`, `tickLag()`, a `visibilitychange` listener, and constants `warmTickMs=5000`, `hiddenTickGapMs=65000`, `maxTickLagMs=120000`. The warmer now pings earlier by the worst recent tick gap.
2. **`claude-agent` provider settings.** `cacheTtlMs` 5 min -> 60 min, `warmMarginMs` 15 s -> 60 s, and a new per-provider `maxIdleMs` of 3 h (via `idleLimit(provider)`).
3. **Expiry hook.** `reportedExpiry()` in `cacheStats` reads an expiry or TTL from the latest assistant message if opencode ever stores one. It does nothing today, and the field names it looks for are guesses. opencode stores no TTL or expiry per response.

## Established findings

### TTL and quota weights

- The Pro login writes the main-conversation cache with the **1h TTL**. A CLI test survived a 6.5-minute gap, and the logs show `ephemeral_1h_input_tokens`.
- Quota weights were fitted on 113 five-hour readings (R² 0.996). Each weight's best fit matches the Zenn study:
  - input 1, cache write **1.25**, cache read 0.025, output 5 (including reasoning)
  - model weights: Opus 2.2, Sonnet 1.5
- Cache writes weigh 1.25 for both 1h and 5m TTL, so **the 1h TTL costs no extra quota**.
- Window size: about 0.138M weighted units per 1% on the 5h window, about 1.0M per 1% on the weekly window.
- The first 5h window reached 98% in about 1.6 hours.
- Normal requests cost the same in opencode and Claude Code: about 20k units per 100k of context on Opus in both, within 2%.

### Rebuilds are the waste

- A **rebuild** is a request that reads only the system prompt (24,741 tokens, or 25,341 / 25,417 in some sessions) and rewrites the whole conversation.
- Rebuilds are about **55% of all `claude-agent` usage** in opencode, so overall use is about 2.2x what it needs to be.
- The cache is not lost: the next request reads the rebuilt prefix fully. The system block has `scope: "global"`, which is why exactly that part hits.
- Claude Code logs mark each request as `thread: create` or `thread: continue`:

| Request type | Rebuild (>= 40k written) | Hit or small |
|---|---|---|
| `create` | 40 | 28 |
| `continue` | **0** | 342 |

### Triggers seen in `opencode.db`

| Since the previous response | Rebuild rate |
|---|---|
| Nothing special (mid-turn) | 4-6% |
| A "Code Mode tool catalog has changed" notice | 24% |
| A new user message | about 40% |

- There were 157 tool-catalog notices, mostly the `browser` namespace dropping out and coming back.
- One 7-minute shell call (a `Start-Sleep 390` TTL test) was followed by a rebuild.

### Plugin reloads and edits

- Plugin-file edits raise the odds: user turns rebuild 57% after an edit and 37% without. Mid-turn: 13% after an edit, 6% without.
- There were 130 plugin-load bursts on 12-12. A location reload or evict was followed by a rebuild on 3 of 5 user turns.
- They do not explain most rebuilds: 24 of 32 had no edit just before, and 17:00-18:00 had 23 load bursts but only 1 rebuild in 133 responses.

### Triage correlation (strongest lead, correlational only)

- Triage injects a fresh `<suggested_skills>` block into the latest user message on every request. It is never persisted: 0 of 254 stored user messages contain it.
- In 36 user turns (first messages of each file excluded):

| New message carried the block | Turns | Rebuilds |
|---|---|---|
| Yes | 17 | **13 (76%)** |
| No | 19 | **3 (16%)** |

- On a new thread, opencode sends the whole history as one `<conversation-checkpoint>` text blob of 59k-303k characters, and 20 of 21 blob variants contain suggestion blocks.
- So a changed history could force a new thread. The actual `continue` vs `create` rule is not known.

### Data corrections

- The JSONL per-request totals double count history copied into forked session files. The `opencode.db` numbers do not.
- The only Claude Code CLI session in the logs is Opus, 22:36-23:00 on 12-12, with 0 rebuilds in 77 requests. There is no Sonnet CLI baseline.
- The warmer's pings are user messages, so on `claude-agent` they probably trigger rebuilds. This is inferred, not tested.

## Still unknown

- Why a new thread misses a cache that is still warm. Guess: the message cache is thread-scoped.
- Why opencode starts a new thread on about 40% of user turns, and what it compares.
- Whether triage or plugin reloads are a cause or just correlated.
- The headless-penalty question (see below).

## Headless penalty (Agent SDK vs interactive)

The Zenn study reports about 2x on the 5h meter and 1.25x on the weekly meter for `claude -p` and Agent SDK traffic. On this Pro account it is **unresolved**: the 5h window size fits "no penalty" if Pro is 1/20 of Max 20x, but the weekly size fits neither case. Settling it needs an interactive control run with `/usage` before and after.

## Proposed next steps (not yet done)

1. **Direct triage test.** Set `autoSuggest: false` on the `opencode-triage` entry in `opencode.json`. Restart opencode, open a fresh session, and send about 8 messages 1-3 minutes apart without editing plugin files. Count `thread: create` requests and rebuilds. If they drop from about 40% of turns to under 10%, triage is confirmed.
2. **Fix the browser flapping.** Find where the in-app `browser` namespace connects and disconnects.
3. **Disable the warmer for `claude-agent`**, since a ping probably causes a rebuild.
4. **Report the `create`-per-turn behaviour to the opencode maintainers**, with the `create` vs `continue` table.
5. **Headless-penalty control run.** A fixed task in the interactive `claude` TUI versus opencode `claude-agent`, with `/usage` before and after each.
