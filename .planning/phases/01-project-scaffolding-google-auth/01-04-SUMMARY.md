---
phase: 01-project-scaffolding-google-auth
plan: 04
subsystem: auth
tags: [nextauth, google-oauth, middleware, api-proxy, react, nextjs]

# Dependency graph
requires:
  - phase: 01-project-scaffolding-google-auth
    provides: "Next.js 16 frontend project with React 19, TailwindCSS 4, shadcn Button/Card components"
provides:
  - "NextAuth.js 5 Google OAuth with themany.com domain restriction"
  - "Auth middleware redirecting unauthenticated users to /login"
  - "API proxy to backend with X-User-Email header injection"
  - "Login page with Google sign-in and error handling"
  - "Landing page with welcome message and sign-out"
  - "SessionProvider wrapper for client-side session access"
  - "Simplified ApiClient for backend communication"
affects: [01-05-integration-verification, 02-folders-document-management, 03-html-upload-viewer-sharing]

# Tech tracking
tech-stack:
  added: []
  patterns: [nextauth-v5-google-oauth, domain-restriction-signin-callback, api-proxy-session-injection, middleware-auth-guard]

key-files:
  created:
    - frontend/src/lib/auth.ts
    - frontend/src/lib/api.ts
    - frontend/src/middleware.ts
    - frontend/src/app/api/auth/[...nextauth]/route.ts
    - frontend/src/app/api/proxy/[...path]/route.ts
    - frontend/src/components/providers.tsx
    - frontend/src/app/layout.tsx
    - frontend/src/app/page.tsx
    - frontend/src/app/login/page.tsx
    - frontend/.env.local
  modified: []

key-decisions:
  - "Domain restriction via both Google hd param (UI hint) and signIn callback email check (enforcement)"
  - "API proxy injects X-User-Email from NextAuth session server-side, not client-side"
  - "Simplified ApiClient with no domain-specific APIs -- will extend in Phase 2"
  - "Google OAuth credentials left as placeholders -- not found in swarmify keys"

patterns-established:
  - "Auth: NextAuth.js 5 with auth() wrapper for server-side session in middleware and API routes"
  - "API proxy: All backend requests go through /api/proxy which adds user identity automatically"
  - "Pages: Client components use useSession() from next-auth/react via SessionProvider"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: 4min
completed: 2026-03-26
---

# Phase 1 Plan 4: Frontend Auth Summary

**NextAuth.js 5 Google OAuth with themany.com domain restriction, auth middleware, X-User-Email API proxy, and login/landing pages**

## Performance

- **Duration:** 4 min
- **Started:** 2026-03-26T21:37:53Z
- **Completed:** 2026-03-26T21:41:54Z
- **Tasks:** 2
- **Files created:** 10

## Accomplishments
- NextAuth.js 5 configured with Google provider, domain restriction in signIn callback, and hd parameter
- Auth middleware redirects unauthenticated users to /login with no DEV_BYPASS
- API proxy forwards requests to backend on port 3030, injecting X-User-Email header from session
- Login page with Google sign-in button, error handling, and TMG Docs branding
- Landing page showing welcome message with user name and sign-out button

## Task Commits

Each task was committed atomically:

1. **Task 1: NextAuth config, middleware, and API proxy** - `146d1df` (feat)
2. **Task 2: Login page, landing page, layout, and providers** - `15de7ce` (feat)

**Plan metadata:** `5c9a369` (docs: complete plan)

## Files Created/Modified
- `frontend/src/lib/auth.ts` - NextAuth.js 5 config with Google provider + domain restriction
- `frontend/src/lib/api.ts` - Simplified ApiClient class for backend communication via proxy
- `frontend/src/middleware.ts` - Auth guard redirecting unauthenticated users to /login
- `frontend/src/app/api/auth/[...nextauth]/route.ts` - NextAuth catch-all route handler
- `frontend/src/app/api/proxy/[...path]/route.ts` - API proxy to backend with X-User-Email injection
- `frontend/src/components/providers.tsx` - SessionProvider wrapper for client components
- `frontend/src/app/layout.tsx` - Root layout with Geist fonts, Providers, TMG Docs metadata
- `frontend/src/app/page.tsx` - Landing page with welcome message and sign-out
- `frontend/src/app/login/page.tsx` - Login page with Google sign-in, error handling, branding
- `frontend/.env.local` - Auth secret, URLs, Google OAuth credential placeholders

## Decisions Made
- Domain restriction enforced at two levels: Google `hd` param restricts the OAuth consent screen to themany.com accounts, and `signIn` callback verifies `email.endsWith("@themany.com")` as a server-side enforcement
- API proxy injects X-User-Email header server-side from NextAuth session rather than client-side, preventing spoofing
- Simplified ApiClient removes all TMG board domain-specific APIs (documents, meetings, decisions, ideas, admin, categories) -- will be extended with folder/document APIs in Phase 2
- Google OAuth credentials left as placeholders in .env.local since none found in swarmify keys or tmg-board env files

## Deviations from Plan

None - plan executed exactly as written.

## Issues Encountered
None

## User Setup Required

Google OAuth credentials need to be configured before the auth flow will work:
- `GOOGLE_CLIENT_ID` - from Google Cloud Console OAuth 2.0 credentials
- `GOOGLE_CLIENT_SECRET` - from Google Cloud Console OAuth 2.0 credentials
- These should be set in `frontend/.env.local`

## Next Phase Readiness
- Frontend auth flow is complete and ready for integration testing (plan 01-05)
- Backend auth endpoints (plan 01-02) are needed for full end-to-end auth flow
- Google OAuth credentials must be configured before OAuth flow can be tested
- All pages build successfully, routes registered correctly

## Self-Check: PASSED

- All 10 created files verified present on disk
- Commit 146d1df verified in git log (Task 1)
- Commit 15de7ce verified in git log (Task 2)
- Next.js build succeeds with all routes
- TypeScript compilation clean

---
*Phase: 01-project-scaffolding-google-auth*
*Completed: 2026-03-26*
