---
phase: 01-project-scaffolding-google-auth
plan: 02
subsystem: auth
tags: [fastapi, pytest, sqlalchemy, httpx, tdd]

# Dependency graph
requires:
  - phase: 01-01
    provides: FastAPI app, User model, DB session, get_db dependency
provides:
  - Auth /me endpoint with auto-create user from X-User-Email header
  - Domain validation helper (is_valid_domain) for themany.com restriction
  - require_user/get_current_user dependency chain for protected endpoints
  - Pytest test infrastructure with SQLite in-memory DB and TestClient
  - Logout endpoint (session managed by frontend)
affects: [01-04, 01-05]

# Tech tracking
tech-stack:
  added: []
  patterns: [TDD red-green-refactor, env-var override for test isolation, dependency override in TestClient]

key-files:
  created:
    - backend/tests/__init__.py
    - backend/tests/conftest.py
    - backend/tests/test_auth.py
  modified:
    - backend/app/api/auth.py
    - backend/app/models/user.py

key-decisions:
  - "Set DATABASE_URL env var before app imports in conftest for test isolation (avoids PostgreSQL dependency in tests)"
  - "Email stored as lowercase in DB for case-insensitive uniqueness"
  - "Auto-create user derives name from email prefix (part before @)"

patterns-established:
  - "Test isolation: os.environ override before imports + get_db dependency override"
  - "Auth dependency chain: get_current_user (optional) -> require_user (required)"
  - "Domain validation as standalone function for reuse"

requirements-completed: [AUTH-01, AUTH-02]

# Metrics
duration: 3min
completed: 2026-03-26
---

# Phase 1 Plan 02: Auth API + Test Infrastructure Summary

**Auth /me endpoint with auto-create user, case-insensitive domain restriction, and 9-test pytest suite using TDD red-green-refactor flow**

## Performance

- **Duration:** 3 min
- **Started:** 2026-03-26T21:37:54Z
- **Completed:** 2026-03-26T21:40:40Z
- **Tasks:** 1 (TDD: 3 commits)
- **Files modified:** 5

## Accomplishments
- GET /api/auth/me auto-creates users from X-User-Email header with case-insensitive email lookup
- is_valid_domain() function restricts access to @themany.com emails (case-insensitive)
- require_user dependency raises 401 when no header provided, ready for use on protected endpoints
- Full pytest infrastructure with SQLite file-based DB, TestClient, and autouse fixtures
- 9 tests covering health check, auth/me flows, domain restriction, and duplicate prevention

## Task Commits

Each task was committed atomically (TDD pattern):

1. **Task 1 RED: Failing tests** - `fa3eb20` (test)
2. **Task 1 GREEN: Auth implementation** - `00e6084` (feat)
3. **Task 1 REFACTOR: datetime.utcnow cleanup** - `23a0d81` (refactor)

## Files Created/Modified
- `backend/tests/__init__.py` - Test package init
- `backend/tests/conftest.py` - Test fixtures: SQLite DB, TestClient, dependency overrides
- `backend/tests/test_auth.py` - 9 tests across 3 classes (health, auth/me, domain)
- `backend/app/api/auth.py` - Auth endpoints replacing placeholder: /me, /logout, domain validation
- `backend/app/models/user.py` - Updated created_at default to timezone-aware UTC

## Decisions Made
- Used file-based SQLite (`sqlite:///./test.db`) for tests instead of in-memory, with `DATABASE_URL` env var set before app imports to ensure the app's lifespan engine also resolves to SQLite (avoids PostgreSQL connection requirement during tests).
- Email stored lowercase in DB via `x_user_email.lower()` on auto-create, with `func.lower()` queries for case-insensitive lookup.
- User name derived from email prefix (part before @) during auto-create, matching the simplified auth model (no Google profile data on backend).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Test conftest needed DATABASE_URL env override**
- **Found during:** Task 1 GREEN phase
- **Issue:** TestClient triggers app lifespan which calls `Base.metadata.create_all(bind=engine)` using the production PostgreSQL engine, causing connection failure in test environment
- **Fix:** Set `os.environ["DATABASE_URL"] = "sqlite:///./test.db"` before any app imports in conftest.py so `get_settings()` resolves to SQLite on first call
- **Files modified:** backend/tests/conftest.py
- **Verification:** All 9 tests pass without PostgreSQL
- **Committed in:** 00e6084 (GREEN commit)

**2. [Rule 1 - Bug] Replaced deprecated datetime.utcnow()**
- **Found during:** Task 1 REFACTOR phase
- **Issue:** `datetime.utcnow()` is deprecated in Python 3.12+ and scheduled for removal
- **Fix:** Changed to `datetime.now(timezone.utc)` in auth.py and user.py
- **Files modified:** backend/app/api/auth.py, backend/app/models/user.py
- **Verification:** All 9 tests pass, deprecation warnings eliminated
- **Committed in:** 23a0d81 (REFACTOR commit)

---

**Total deviations:** 2 auto-fixed (1 blocking, 1 bug)
**Impact on plan:** Both auto-fixes necessary for test infrastructure to work and for forward compatibility. No scope creep.

## Issues Encountered
None beyond the auto-fixed deviations.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
- Auth endpoints fully functional: get_current_user, require_user, is_valid_domain all exported and tested
- Plan 01-04 (frontend auth) can wire NextAuth.js to send X-User-Email header to these endpoints
- Plan 01-05 (integration verification) can run end-to-end smoke tests against /api/auth/me
- Test infrastructure established: future plans can add tests following the conftest pattern

## Self-Check: PASSED

---
*Phase: 01-project-scaffolding-google-auth*
*Completed: 2026-03-26*
