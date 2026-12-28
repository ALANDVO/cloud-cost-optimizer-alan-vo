# Changelog

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.1 — work-in-progress checkpoint

### Improved
- Backend Dockerfile: removed unnecessary system packages (gcc, libpq-dev) to reduce image size and improve security while maintaining non-root user setup

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

### Fixed
- auth-sso: Fixed Keycloak realm config path in `/api/auth/realm-config` endpoint (was resolving to non-existent `backend/keycloak/realm-export.json`, now correctly resolves to repo root `keycloak/realm-export.json`)



Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Improved
- RightsizeTab: display right-size recommendations using structured RecommendationRow cards (matching WasteTab style) instead of raw JSON output
- Type safety: RightsizeTab and AnalysisDetail rightsizeResults now typed as Analysis['recommendations']
- package.json: updated author URL to alanvo.net

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- Region suggestions and validation per cloud provider in New Analysis form (AWS, GCP, Azure)
- HTML5 datalist autocomplete for region input with provider-specific regions
- Client-side validation to prevent submitting invalid regions

### Tests
- Added test for invalid region validation in NewAnalysis component

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- RightsizeTab and AskTab: clear input field after successful submission (UX improvement)

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-10-13

### Added
- FastAPI backend with create_app factory and lifespan management
- REST API endpoints: `/api/analyze`, `/api/analyses`, `/api/analyses/{id}`, `/api/analyses/{id}/plan`, `/api/analyses/{id}/ask`, `/api/analyses/{id}/rightsize`, `/api/stats`, `/api/health`
- Multi-cloud domain services for AWS (Cost Explorer, CloudWatch, EC2), GCP (Billing, Compute, Monitoring), Azure (Consumption, Compute, Monitor)
- SQLite persistence for Analysis, Recommendation, OptimizationPlan models with UTC timestamps
- LLM service supporting OpenAI-compatible, Anthropic, Gemini, and Ollama providers
- Demo-mode authentication with JWT tokens and CSRF protection (localhost only)
- React + TypeScript + Vite frontend with typed API client
- Dashboard with cost overview cards, provider breakdown, recent analyses
- Analyses list with search, provider filtering, and pagination
- New Analysis form with cloud provider, region, and days selection
- Analysis Detail page with Overview, Waste, Rightsize, Ask Cost AI, and Plan tabs
- Settings page for LLM and cloud provider configuration
- Loading, error, and empty states throughout the UI
- Backend pytest tests (39 tests): API endpoints, domain services, models, authentication
- Frontend Vitest tests (8 tests): Dashboard, Analyses, NewAnalysis, AnalysisDetail components

### Changed
- N/A (initial release)

### Fixed
- N/A (initial release)

### Security
- Demo mode restricted to localhost only; production requires Keycloak OIDC configuration
- JWT tokens signed with configurable secret; HttpOnly SameSite cookies for session management
- CSRF protection on state-changing operations
- No hardcoded secrets; all credentials via environment variables

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
