# plan.md — Hybrid AI Trading Strategy & Signal Analysis Platform (UPDATED)

## 1) Objectives
- Deliver a production-quality hybrid platform that combines:
  - **Multi-indicator consensus** (RSI, MACD, Bollinger, EMA cross, Stochastic, ADX)
  - **AI-generated strategies** with **provider/model switching** (OpenAI / Anthropic / Gemini)
- Support requested markets with free data access:
  - **Forex**, **Gold (XAUUSD proxy via GC=F)**, **Nasdaq indices**, plus extensible catalog (stocks/crypto)
- Provide a polished **Italian-first** UI for: dashboard/watchlist, asset analysis, strategy builder, AI generator, backtesting, alerts + notifications
- Ensure reliability and observability:
  - No mocked data
  - Robust JSON guardrails for AI strategy output
  - Backtests reproducible on historical candles
  - Alerts evaluated and recorded with visible notifications
- **Security/Access Control (Auth Gateway):** Provide a **complete Authentication Gateway** as an **isolated wrapper layer** that:
  - Requires users to **register/login** before accessing any trading features
  - Enforces **manual admin approval** (users start in `pending`)
  - Provides an **admin panel** to approve/reject/delete users
  - Does **not modify core trading business logic** (pure wrapper over existing routes/APIs)

**Status update:**
- Phase 1 (POC) ✅ complete
- Phase 2 (V1 app) ✅ complete; testing ✅ complete; one persistence bug ✅ fixed and verified
- Phase 4 (Auth Gateway)
  - Backend ✅ complete & tested
  - Frontend auth components ✅ complete
  - **Frontend integration (routing + token wiring) ✅ COMPLETED**
  - **E2E validation ✅ COMPLETED (≈95% success rate; no critical issues)**

---

## 2) Implementation Steps

### Phase 1 — Core Workflow POC (Isolation; must pass before app build) ✅ COMPLETED
**Goal:** a single `test_core.py` proves the end-to-end core flow works.

**User stories (POC)**
1. As a trader, I can fetch 1y OHLCV for `EURUSD=X`, `GC=F` (proxy for gold), `^NDX` via yfinance.
2. As a trader, I can compute RSI/MACD/BB/EMA/Stoch/ADX on the fetched candles.
3. As a trader, I can get a **BUY/SELL/NEUTRAL** consensus signal with a confidence score.
4. As a trader, I can generate a strategy spec via AI and choose **OpenAI vs Claude vs Gemini** per run.
5. As a trader, I can backtest a strategy on historical candles and get basic metrics + trade list.

**Delivered (POC)**
- `test_core.py` validates:
  - yfinance fetch (EURUSD=X / GC=F / ^NDX)
  - indicators: RSI, MACD, Bollinger, EMA 20/50, Stochastic, ADX
  - consensus engine output: signal + confidence + per-indicator votes
  - AI strategy generation across **3 providers** (OpenAI/Anthropic/Gemini)
  - simple walk-forward backtest with metrics

---

### Phase 2 — V1 App Development (FastAPI + React; core reused) ✅ COMPLETED
**Goal:** an MVP web app that exposes the proven core via APIs and an Italian UI.

**User stories (V1)**
1. As a trader, I can view a watchlist (Forex/XAU/Nasdaq) with latest consensus signal + confidence.
2. As a trader, I can open an asset page with candlestick chart and indicator overlays.
3. As a trader, I can configure a multi-indicator strategy (weights/toggles) and see the live consensus result.
4. As a trader, I can describe my goal and generate an AI strategy (choose model) and save it.
5. As a trader, I can run a backtest (asset + timeframe + range + strategy) and see metrics + trades.
6. As a trader, I can create alerts and receive in-app notifications.

**Backend (FastAPI) — Delivered**
- Stack: FastAPI + MongoDB (Motor) + yfinance + `ta` indicators + `emergentintegrations` for AI
- Endpoints (implemented):
  - `GET /api/health`
  - `GET /api/providers`
  - `GET /api/assets`
  - `GET /api/market/candles`
  - `GET /api/market/quote`
  - `POST /api/signals/consensus`
  - `POST /api/signals/watchlist`
  - `POST /api/ai/strategy-generate`
  - `GET/POST/DELETE /api/strategies` (+ `GET /api/strategies/{id}`)
  - `POST /api/backtest/run`
  - `GET/POST/DELETE /api/alerts` + toggle + evaluate
  - `GET /api/notifications` + mark read endpoints
- Background worker: alert evaluation loop every 5 minutes (plus manual evaluate endpoint)

**Frontend (React) — Delivered**
- 7 pages (Italian-first):
  - `/dashboard`, `/asset/:symbol`, `/strategies`, `/builder`, `/ai-generator`, `/backtest`, `/alerts`
- Global provider/model switcher in header + persistence (localStorage)
- Notifications dropdown in header
- Dark quant-finance design system applied (`/app/design_guidelines.md`)

**Testing — Completed**
- Backend: 100% (core checks)
- Frontend: 95% initially; 1 persistence bug fixed

---

### Phase 3 — Alerts + Notifications Hardening (Polish/Scale) ⏭️ OPTIONAL / NEXT
**Goal:** improve robustness, performance, and user control of alerting/real-time behavior.

**User stories (Alerts & hardening)**
1. As a trader, I can set alert polling frequency per alert (1m/5m/15m).
2. As a trader, I can see richer notification context (snapshot of votes, price, timeframe).
3. As a trader, I can trust the system with clearer errors, retries, and logs.

**Steps (proposed)**
1. Add caching layer for candles/indicators by symbol/interval/range (reduce yfinance calls).
2. Add per-alert schedule (store interval, next_run) and evaluate accordingly.
3. Rate limiting / queue for AI generation to avoid spikes.
4. Improve notification UX: filter unread, group by symbol, quick-jump to asset page.
5. Observability: structured logs + endpoint timing + worker status endpoint.

**Testing (proposed)**
- Create low-threshold alerts; verify trigger/notification within expected timeframe.
- Simulate yfinance failures; ensure retries and non-blocking behavior.

---

### Phase 4 — Authentication Gateway (Secure Wrapper; no core app changes) ✅ COMPLETED
**Goal:** implement a secure, isolated auth layer that protects the existing trading app without rewriting business components.

**Requirements**
- Users can **register** and then remain **pending** until manually approved.
- Users can **login** and see appropriate state handling:
  - `pending` → Pending screen
  - `rejected` → Rejected screen
  - `approved` → full access
- An **admin panel** allows listing users and **approve/reject/delete**.
- Auth is a **wrapper**:
  - No modifications to core strategy/backtest/alerts logic
  - Only route protection + token injection into existing API client

**Backend (Auth Gateway) — Delivered ✅**
- JWT-based auth with status workflow: `pending/approved/rejected`
- Admin endpoints:
  - `POST /api/auth/admin/login`
  - `GET /api/auth/admin/users`
  - `POST /api/auth/admin/users/{user_id}/approve`
  - `POST /api/auth/admin/users/{user_id}/reject`
  - `DELETE /api/auth/admin/users/{user_id}`
- User endpoints:
  - `POST /api/auth/register`
  - `POST /api/auth/login`
  - `GET /api/auth/me`
  - `POST /api/auth/logout`
- Middleware protects business routes under `/api/*` (excluding auth endpoints)

**Frontend (Auth UI) — Delivered ✅**
- Isolated auth module under `/app/frontend/src/auth/`:
  - `AuthContext.jsx` (token storage, `me`, login/register, axios interceptors)
  - `AuthGate.jsx` (route gating; handles Pending/Rejected)
  - Pages: `LoginPage`, `RegisterPage`, `PendingScreen`, `RejectedScreen`, `AdminLoginPage`, `AdminDashboard`
  - `auth/api.js` dedicated axios client for `/api/auth/*`

**Frontend Integration (Routing + Token Wiring) — Completed ✅**
1. `/app/frontend/src/App.js` updated to:
   - Wrap the app with `<AuthProvider>`
   - Protect trading routes using `<AuthGate>`
   - Expose public routes:
     - `/auth/login`, `/auth/register`
     - `/admin/login`
   - Expose protected admin route:
     - `/admin` guarded via `<AuthGate adminOnly>`
2. JWT injection confirmed:
   - Authorization header automatically attached to all business `/api/*` calls via interceptor on the shared axios client (`/app/frontend/src/lib/api.js`)
   - 401 responses force logout and return user to login

**E2E Verification — Completed ✅ (≈95% success)**
- Verified flows:
  - Register → pending
  - Admin login → approve/reject users
  - Approved user → login → access trading app
  - Protected routes redirect to `/auth/login` when unauthenticated
  - Core trading features (dashboard, signals, AI strategy generation) work behind auth

**Known minor issues (not blocking Auth release)**
- **MEDIUM:** `/api/market/candles` occasional “index out of bounds” for certain symbols/date ranges (flaky; needs robustness hardening)
- **LOW:** email validation rejects some `.test` domains (use `.com/.org` during testing)

---

## 3) Next Actions (immediate)
1. **(Optional) Hardening fix:** Stabilize `/api/market/candles` to avoid occasional index errors (recommended next).
2. **(Optional) Validation tweak:** relax email validation to allow additional TLDs (including `.test`) if desired.
3. Decide whether to start Phase 3 hardening (caching/scheduling/observability) now that auth is stable.

---

## 4) Success Criteria

**POC success** ✅
- yfinance fetch works for forex/gold/nasdaq with non-empty OHLCV.
- Indicators computed without runtime errors; NaNs handled.
- Consensus signal returns deterministic structure: `{signal, confidence, score, votes}`.
- AI provider switching works and returns parseable JSON strategy spec for all 3 providers.
- Backtest runs end-to-end and outputs metrics + trades.

**V1 success** ✅
- UI can generate and save strategies (manual + AI) and run backtests.
- Dashboard and asset pages render charts and latest signals reliably.
- Alerts + notifications functional (manual evaluate + background worker).
- Provider/model selection persists across reloads.

**Auth Gateway success (Phase 4)** ✅
- Unauthenticated users cannot access `/dashboard`, `/asset/:symbol`, `/strategies`, `/builder`, `/ai-generator`, `/backtest`, `/alerts`.
- Registration creates a `pending` user and UI shows Pending screen.
- Admin can login and approve/reject/delete users; state updates are visible.
- Approved user can login and access the full trading app.
- JWT is attached to all protected API calls; 401 forces logout.
- Core trading logic remains unchanged (auth is a wrapper layer only).

**Hardening success (Phase 3, optional)**
- Alerts trigger under real market data polling with configurable schedules.
- Reduced yfinance load via caching; improved responsiveness.
- Clear error surfaces and stable operations under intermittent data/API issues.
