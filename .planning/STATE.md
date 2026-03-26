# Project State: TMG Document Sharing

## Project Reference

See: .planning/PROJECT.md (updated 2026-03-13)

**Core value:** Users can quickly share and view HTML documents with their team via a clean, full-screen viewer with direct links
**Current focus:** Phase 1 — Project Scaffolding + Google Auth
**Current plan:** 01-05 (next to execute)

## Phase Status

| # | Phase | Status |
|---|-------|--------|
| 1 | Project Scaffolding + Google Auth | In progress (4/5 plans complete: 01-01, 01-02, 01-03, 01-04) |
| 2 | Folders + Document Management | Not started |
| 3 | HTML Upload + Viewer + Sharing | Not started |

## Decisions

- Adapted TMG board frontend as base, removing unused radix-ui packages (plan 01-03)
- Port 3031 for dev server to avoid collisions with other swarmify projects (plan 01-03)
- Dark theme by default with CSS custom properties for shadcn compatibility (plan 01-03)
- Placeholder auth router so main.py is written in final form from day one (plan 01-01)
- Stripped TMG board cruft (roles, whitelist, docusign, S3) while keeping dual SQLite/PostgreSQL support (plan 01-01)
- Set DATABASE_URL env var before app imports in conftest for test isolation (plan 01-02)
- Email stored as lowercase in DB for case-insensitive uniqueness (plan 01-02)
- Auto-create user derives name from email prefix (plan 01-02)
- Domain restriction via both Google hd param (UI hint) and signIn callback email check (enforcement) (plan 01-04)
- API proxy injects X-User-Email from NextAuth session server-side, not client-side (plan 01-04)
- Simplified ApiClient with no domain-specific APIs -- will extend in Phase 2 (plan 01-04)
- Google OAuth credentials left as placeholders -- not found in swarmify keys (plan 01-04)

## Performance Metrics

| Phase-Plan | Duration | Tasks | Files |
|------------|----------|-------|-------|
| 01-01 | 2min | 2 | 18 |
| 01-02 | 3min | 1 | 5 |
| 01-03 | 2min | 1 | 10 |
| 01-04 | 4min | 2 | 10 |

## Reference Project

TMG board (midlifedad/tmg-board) cloned at `/Users/amirhaque/Files/swarmify/agents/drew/tmg-board` — use as reference for auth patterns, layout, and API proxy setup.

## Last Session

- **Stopped at:** Completed 01-04-PLAN.md
- **Timestamp:** 2026-03-26T21:41:54Z

---
*Last updated: 2026-03-26 after completing plan 01-04*
