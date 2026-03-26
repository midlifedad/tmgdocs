---
phase: 1
slug: project-scaffolding-google-auth
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-03-13
---

# Phase 1 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (backend) |
| **Config file** | none — Wave 0 installs |
| **Quick run command** | `cd backend && python -m pytest tests/ -x -q` |
| **Full suite command** | `cd backend && python -m pytest tests/ -v` |
| **Estimated runtime** | ~5 seconds |

---

## Sampling Rate

- **After every task commit:** Run `cd backend && python -m pytest tests/ -x -q`
- **After every plan wave:** Run `cd backend && python -m pytest tests/ -v`
- **Before `/gsd:verify-work`:** Full suite must be green
- **Max feedback latency:** 5 seconds

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|-----------|-------------------|-------------|--------|
| 1-01-01 | 01 | 1 | AUTH-02 | unit | `pytest tests/test_auth.py::test_domain_restriction -x` | ❌ W0 | ⬜ pending |
| 1-01-02 | 01 | 1 | AUTH-01 | manual-only | Manual: sign in with Google in browser | N/A | ⬜ pending |
| 1-01-03 | 01 | 1 | AUTH-03 | manual-only | Manual: visit / without session, verify redirect | N/A | ⬜ pending |
| 1-01-04 | 01 | 1 | AUTH-04 | manual-only | Manual: sign in, refresh, verify still signed in | N/A | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `backend/tests/test_auth.py` — covers AUTH-02 domain restriction
- [ ] `backend/tests/conftest.py` — shared fixtures (test DB session, test client)
- [ ] `backend/pyproject.toml` — pytest configuration
- [ ] Framework install: `pip install pytest httpx` — pytest + async test client

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Google OAuth sign-in | AUTH-01 | Requires real Google OAuth redirect flow | Open browser, click Sign In, authenticate with Google |
| Unauthenticated redirect | AUTH-03 | Requires browser session/cookie handling | Visit / without session, verify redirect to /login |
| Session persistence | AUTH-04 | Requires browser cookie persistence across refresh | Sign in, refresh page, verify still authenticated |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 5s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
