# Phase 1: Project Scaffolding + Google Auth - Research

**Researched:** 2026-03-13
**Domain:** Next.js 16 + FastAPI + NextAuth.js 5 + Google OAuth
**Confidence:** HIGH

## Summary

This phase scaffolds a new Next.js + FastAPI project by copying and stripping down the proven TMG Board reference project (`/Users/amirhaque/Files/swarmify/agents/drew/tmg-board`). The reference project uses Next.js 16.1.4, React 19.2.3, NextAuth.js 5.0.0-beta.30 with Google OAuth, FastAPI with SQLAlchemy, TailwindCSS 4, and a proxy route pattern. All of these are working together in production.

The key simplification for tmgdocs vs tmg-board: **domain-based restriction** (any `@themany.com` email can sign in) instead of the board's **whitelist approach** (only pre-registered board members). This means the NextAuth `signIn` callback checks email domain suffix instead of querying a backend whitelist. The backend still needs a `users` table to record who has logged in, but it does NOT gate access -- the domain check in NextAuth is the sole authorization gate.

**Primary recommendation:** Copy TMG board's auth infrastructure verbatim (auth.ts, middleware.ts, providers.tsx, proxy route, nextauth route handler), then simplify the signIn callback to use domain restriction instead of backend whitelist verification. Strip all board-specific routes, models, and UI. Set up PostgreSQL with only a `users` table.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|-----------------|
| AUTH-01 | User can sign in with Google OAuth | NextAuth.js 5 Google provider config from TMG board `src/lib/auth.ts` + `src/app/api/auth/[...nextauth]/route.ts` |
| AUTH-02 | Only themany.com domain users can access the app | Simplify TMG board's signIn callback: replace backend whitelist check with `profile.email_verified && profile.email.endsWith("@themany.com")` + Google `hd` parameter |
| AUTH-03 | Unauthenticated users are redirected to login page | TMG board's `src/middleware.ts` handles this exactly -- copy as-is |
| AUTH-04 | User session persists across browser refresh | NextAuth.js JWT strategy with SessionProvider from TMG board handles this -- copy `providers.tsx` wrapping app layout |
</phase_requirements>

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| next | 16.1.4 | Frontend framework | Matches TMG board exactly |
| react / react-dom | 19.2.3 | UI library | Matches TMG board exactly |
| next-auth | 5.0.0-beta.30 | Authentication | Matches TMG board exactly, proven working |
| fastapi | >=0.115.0 | Backend API | Matches TMG board exactly |
| sqlalchemy | >=2.0.25 | ORM | Matches TMG board exactly |
| psycopg2-binary | >=2.9.9 | PostgreSQL driver | Matches TMG board exactly |
| alembic | >=1.13.1 | Database migrations | Matches TMG board exactly |
| uvicorn | >=0.27.0 | ASGI server | Matches TMG board exactly |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| tailwindcss | ^4 | Styling | All UI components |
| @tailwindcss/postcss | ^4 | PostCSS plugin | Build pipeline |
| @radix-ui/react-slot | ^1.2.4 | Slot primitive for Button | UI component composition |
| class-variance-authority | ^0.7.1 | Component variant styling | Button and Card components |
| clsx | ^2.1.1 | Conditional classnames | cn() utility |
| tailwind-merge | ^3.4.0 | Merge tailwind classes | cn() utility |
| lucide-react | ^0.563.0 | Icons | UI icons |
| pydantic-settings | >=2.1.0 | Backend config from env | Settings management |
| python-dotenv | >=1.0.0 | .env file loading | Local development |
| typescript | ^5 | Type checking | Frontend type safety |

### What to EXCLUDE (TMG board deps not needed)
| Library | Reason |
|---------|--------|
| @radix-ui/react-avatar | No user avatars needed in v1 |
| @radix-ui/react-dialog | No modals in Phase 1 |
| @radix-ui/react-dropdown-menu | No dropdowns in Phase 1 |
| @radix-ui/react-label | No form labels in Phase 1 |
| @radix-ui/react-select | No selects in Phase 1 |
| @radix-ui/react-tabs | No tabs in Phase 1 |
| docusign-esign | Not needed -- no signing |
| boto3 | Not needed -- local storage, not S3 |
| google-auth / google-auth-oauthlib | Not needed -- domain check in NextAuth, not backend token verification |
| httpx | Not needed in Phase 1 |

### Installation

**Frontend:**
```bash
npx create-next-app@16.1.4 frontend --typescript --tailwind --eslint --app --src-dir
cd frontend
npm install next-auth@5.0.0-beta.30 @radix-ui/react-slot class-variance-authority clsx tailwind-merge lucide-react
```

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn[standard] sqlalchemy psycopg2-binary alembic pydantic[email] pydantic-settings email-validator python-dotenv python-multipart
```

## Architecture Patterns

### Recommended Project Structure
```
tmgdocs/
├── frontend/
│   ├── package.json
│   ├── next.config.ts
│   ├── tsconfig.json
│   ├── postcss.config.mjs
│   ├── eslint.config.mjs
│   ├── public/
│   └── src/
│       ├── app/
│       │   ├── api/
│       │   │   ├── auth/[...nextauth]/route.ts    # NextAuth handler
│       │   │   └── proxy/[...path]/route.ts        # Backend proxy
│       │   ├── login/page.tsx                      # Login page
│       │   ├── layout.tsx                          # Root layout with Providers
│       │   ├── page.tsx                            # Landing page (simple)
│       │   └── globals.css                         # TailwindCSS + theme vars
│       ├── components/
│       │   ├── providers.tsx                       # SessionProvider wrapper
│       │   └── ui/
│       │       ├── button.tsx                      # shadcn-style Button
│       │       └── card.tsx                        # shadcn-style Card
│       ├── lib/
│       │   ├── auth.ts                             # NextAuth config + Google provider
│       │   ├── api.ts                              # API client (simplified)
│       │   └── utils.ts                            # cn() utility
│       └── middleware.ts                            # Auth middleware (redirect to login)
├── backend/
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── Procfile
│   ├── migrations/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   └── app/
│       ├── __init__.py
│       ├── main.py                                 # FastAPI app + CORS + health
│       ├── config.py                               # Settings from env
│       ├── db/
│       │   ├── __init__.py
│       │   └── session.py                          # Engine + SessionLocal + Base
│       ├── models/
│       │   ├── __init__.py
│       │   └── user.py                             # User model (simple)
│       ├── schemas/
│       │   ├── __init__.py
│       │   └── user.py                             # User Pydantic schemas
│       └── api/
│           ├── __init__.py
│           └── auth.py                             # Auth endpoints (simplified)
└── .planning/                                      # Already exists
```

### Pattern 1: NextAuth.js 5 with Google Domain Restriction
**What:** Use NextAuth.js signIn callback to restrict to themany.com domain
**When to use:** Always -- this is the sole authorization gate

**Simplified auth.ts (adapted from TMG board):**
```typescript
// Source: TMG board src/lib/auth.ts, simplified for domain restriction
import NextAuth from "next-auth";
import Google from "next-auth/providers/google";

export const { handlers, signIn, signOut, auth } = NextAuth({
  providers: [
    Google({
      clientId: process.env.GOOGLE_CLIENT_ID!,
      clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
      authorization: {
        params: {
          prompt: "select_account",
          hd: "themany.com", // Hint to Google to show only themany.com accounts
        },
      },
    }),
  ],
  pages: {
    signIn: "/login",
    error: "/login",
  },
  callbacks: {
    async signIn({ profile }) {
      // Domain restriction: only allow verified themany.com emails
      if (!profile?.email_verified) return false;
      if (!profile?.email?.endsWith("@themany.com")) return false;
      return true;
    },
    async jwt({ token, user }) {
      if (user?.email) {
        token.email = user.email;
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        session.user.email = token.email as string;
      }
      return session;
    },
  },
});
```

### Pattern 2: API Proxy Route (avoid CORS)
**What:** Next.js route handler proxies API calls to FastAPI backend
**When to use:** All frontend-to-backend communication

The proxy route at `src/app/api/proxy/[...path]/route.ts` forwards requests to `BACKEND_URL`, avoiding CORS issues entirely. Copy from TMG board verbatim -- the pattern is generic and works for any backend.

The proxy also injects `X-User-Email` header from the authenticated session, so the backend knows who is making the request without needing its own auth layer.

### Pattern 3: Middleware-based Auth Guard
**What:** Next.js middleware redirects unauthenticated users to /login
**When to use:** Automatically on every request via middleware.ts

Copy from TMG board. The middleware uses `auth()` from NextAuth to check session, redirects to `/login` if missing. Key points:
- Public routes: `/login`, `/api/auth`
- Static files excluded via regex matcher
- API proxy routes pass through (backend handles its own auth)

### Pattern 4: SessionProvider Wrapper
**What:** `SessionProvider` from `next-auth/react` wraps the entire app
**When to use:** Root layout.tsx

```typescript
// providers.tsx - identical to TMG board
"use client";
import { SessionProvider } from "next-auth/react";
export function Providers({ children }: { children: React.ReactNode }) {
  return <SessionProvider>{children}</SessionProvider>;
}
```

### Pattern 5: Simplified Backend Auth (X-User-Email header)
**What:** Backend trusts X-User-Email header from proxy (frontend handles real auth)
**When to use:** All backend endpoints that need to know the user

```python
# Simplified dependency -- no backend whitelist check needed
async def get_current_user(
    x_user_email: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> Optional[User]:
    if not x_user_email:
        return None
    # Auto-create user on first API call (they already passed Google auth)
    user = db.query(User).filter(User.email == x_user_email).first()
    if not user:
        user = User(email=x_user_email, name=x_user_email.split("@")[0])
        db.add(user)
        db.commit()
        db.refresh(user)
    return user
```

### Anti-Patterns to Avoid
- **Backend whitelist gating:** TMG board checks backend whitelist during signIn. DO NOT copy this. Our domain check in NextAuth is sufficient.
- **Hardcoded seed data:** TMG board seeds specific board members. DO NOT copy this. Users auto-create on first login.
- **Complex permission system:** TMG board has Permission/RolePermission models. DO NOT copy. All users are equal in tmgdocs.
- **Multiple Radix UI components in Phase 1:** Only Button and Card are needed for the login page. Everything else can be added later.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Google OAuth flow | Custom OAuth implementation | NextAuth.js 5 Google provider | Token refresh, CSRF, session management handled |
| Session persistence | Cookie management from scratch | NextAuth.js JWT strategy + SessionProvider | Handles refresh, expiry, secure cookies |
| Auth middleware | Custom route guards in each page | Next.js middleware.ts with `auth()` | Single place, runs before every request |
| API proxy | Custom fetch wrapper with CORS config | `/api/proxy/[...path]/route.ts` | Avoids CORS entirely, forwards headers |
| CSS utility merging | Manual className concatenation | `cn()` from clsx + tailwind-merge | Handles conflicts properly |
| Database migrations | Manual SQL scripts | Alembic | Tracks versions, handles up/down |

**Key insight:** The TMG board project has already solved all infrastructure problems. Copy the proven patterns, strip the domain logic.

## Common Pitfalls

### Pitfall 1: Forgetting AUTH_SECRET
**What goes wrong:** NextAuth.js 5 throws a cryptic error at runtime
**Why it happens:** AUTH_SECRET (or NEXTAUTH_SECRET) is required for JWT encryption but easy to forget
**How to avoid:** Generate with `npx auth secret` or `openssl rand -base64 32`, put in `.env.local`
**Warning signs:** "MissingSecret" error or "JWE" decryption errors

### Pitfall 2: Domain check only in `hd` parameter
**What goes wrong:** Users from other domains can still sign in if they manipulate the OAuth flow
**Why it happens:** The `hd` parameter is a UI hint to Google, not a security enforcement
**How to avoid:** ALWAYS verify domain in the `signIn` callback: `profile.email.endsWith("@themany.com")` -- the `hd` param is convenience, the callback is security
**Warning signs:** Non-themany.com users gaining access

### Pitfall 3: Backend trailing slash redirects breaking POST
**What goes wrong:** FastAPI returns 307 redirects for POST requests missing trailing slashes
**Why it happens:** FastAPI's default `redirect_slashes=True` behavior
**How to avoid:** Set `redirect_slashes=False` in FastAPI app constructor (TMG board already does this)
**Warning signs:** POST/PUT requests getting 307 responses

### Pitfall 4: Next.js 16 dynamic route params are now Promises
**What goes wrong:** `params.path` is undefined; build errors about sync access
**Why it happens:** Next.js 15+ changed dynamic route params to be async (Promise)
**How to avoid:** Use `const { path } = await params;` pattern (TMG board's proxy route already does this)
**Warning signs:** TypeScript errors about params, `undefined` path segments

### Pitfall 5: Missing CORS origins for local development
**What goes wrong:** API calls from frontend fail with CORS errors
**Why it happens:** FastAPI CORS middleware doesn't include the frontend dev URL
**How to avoid:** Include `http://localhost:<frontend-port>` in CORS origins config. Use API proxy route to bypass CORS entirely (preferred).
**Warning signs:** Browser console showing "blocked by CORS policy"

### Pitfall 6: Port conflicts with TMG Board
**What goes wrong:** tmgdocs dev server conflicts with tmg-board if both running
**Why it happens:** TMG board uses ports 3010/3011; if tmgdocs uses same ports, collision
**How to avoid:** Register unique ports for tmgdocs via `swarmify ports set tmgdocs --backend <port> --frontend <port>`. Suggested: backend 3030, frontend 3031.
**Warning signs:** "EADDRINUSE" errors on startup

### Pitfall 7: create-next-app overwriting project files
**What goes wrong:** Running `create-next-app` in the existing repo directory overwrites `.git` or `.planning`
**Why it happens:** create-next-app initializes a fresh project
**How to avoid:** Run `create-next-app` to create `frontend/` subdirectory, NOT the root. Or manually scaffold from TMG board files.
**Warning signs:** Git history lost, planning files deleted

## Code Examples

### Environment Variables (.env.local for frontend)
```bash
# NextAuth
AUTH_SECRET=<generate-with-openssl-rand-base64-32>
NEXTAUTH_URL=http://localhost:3031

# Google OAuth (same credentials as TMG board)
GOOGLE_CLIENT_ID=<from-swarmify-keys>
GOOGLE_CLIENT_SECRET=<from-swarmify-keys>

# Backend URL (for proxy route)
BACKEND_URL=http://localhost:3030
```

### Environment Variables (.env for backend)
```bash
# Database
DATABASE_URL=postgresql://tmgdocs:tmgdocs@localhost:5432/tmg_docs

# App
DEBUG=true
BASE_URL=http://localhost:3031
```

### Minimal User Model (backend)
```python
# Source: Adapted from TMG board app/models/member.py
from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.db.session import Base

class User(Base):
    """User model - auto-created on first Google sign-in."""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    google_id: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_login_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
```

### Minimal FastAPI main.py
```python
# Source: Adapted from TMG board app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.api import auth
from app.db.session import engine, Base

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="TMG Docs API",
    version="0.1.0",
    docs_url="/api/docs" if settings.debug else None,
    lifespan=lifespan,
    redirect_slashes=False,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "version": "0.1.0"}
```

### Simplified Backend Settings
```python
# Source: Adapted from TMG board app/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    database_url: str = "postgresql://tmgdocs:tmgdocs@localhost:5432/tmg_docs"
    debug: bool = False
    cors_origins: list[str] = [
        "http://localhost:3031",
        "https://tmgdocs.themany.com",
    ]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache
def get_settings() -> Settings:
    return Settings()
```

### Landing Page (post-login)
```typescript
// Simple landing page -- just shows "Welcome, {name}"
"use client";
import { useSession } from "next-auth/react";

export default function HomePage() {
  const { data: session } = useSession();
  return (
    <div className="min-h-screen flex items-center justify-center bg-background">
      <div className="text-center">
        <h1 className="text-3xl font-bold">TMG Docs</h1>
        <p className="text-muted-foreground mt-2">
          Welcome, {session?.user?.name || "User"}
        </p>
      </div>
    </div>
  );
}
```

## Files to Copy from TMG Board (with modifications)

| TMG Board File | Copy To | Modifications |
|----------------|---------|---------------|
| `frontend/package.json` | `frontend/package.json` | Strip unnecessary deps, rename, change ports |
| `frontend/next.config.ts` | `frontend/next.config.ts` | Copy as-is (empty config) |
| `frontend/tsconfig.json` | `frontend/tsconfig.json` | Copy as-is |
| `frontend/postcss.config.mjs` | `frontend/postcss.config.mjs` | Copy as-is |
| `frontend/eslint.config.mjs` | `frontend/eslint.config.mjs` | Copy as-is |
| `frontend/src/lib/auth.ts` | `frontend/src/lib/auth.ts` | **Simplify**: domain check instead of backend whitelist |
| `frontend/src/lib/utils.ts` | `frontend/src/lib/utils.ts` | Copy as-is |
| `frontend/src/lib/api.ts` | `frontend/src/lib/api.ts` | **Strip**: remove all domain APIs, keep only ApiClient + authApi basics |
| `frontend/src/middleware.ts` | `frontend/src/middleware.ts` | Copy as-is (already generic) |
| `frontend/src/app/api/auth/[...nextauth]/route.ts` | Same path | Copy as-is |
| `frontend/src/app/api/proxy/[...path]/route.ts` | Same path | Copy as-is (already generic) |
| `frontend/src/app/layout.tsx` | Same path | Change title/description |
| `frontend/src/app/globals.css` | Same path | Copy as-is (dark theme) |
| `frontend/src/app/login/page.tsx` | Same path | Change title text from "TMG Board Portal" to "TMG Docs" |
| `frontend/src/app/page.tsx` | Same path | **Replace entirely**: simple welcome page |
| `frontend/src/components/providers.tsx` | Same path | Copy as-is |
| `frontend/src/components/ui/button.tsx` | Same path | Copy as-is |
| `frontend/src/components/ui/card.tsx` | Same path | Copy as-is |
| `backend/requirements.txt` | Same path | **Strip**: remove docusign, boto3, google-auth |
| `backend/alembic.ini` | Same path | Copy as-is |
| `backend/migrations/env.py` | Same path | Copy as-is |
| `backend/app/config.py` | Same path | **Strip**: remove docusign, S3, google creds |
| `backend/app/main.py` | Same path | **Strip**: remove all routers except auth, remove seed data |
| `backend/app/db/` | Same path | Copy session.py as-is |
| `backend/app/models/member.py` | `app/models/user.py` | **Simplify**: rename to User, remove role/soft-delete |
| `backend/app/schemas/member.py` | `app/schemas/user.py` | **Simplify**: rename, remove role |
| `backend/app/api/auth.py` | Same path | **Simplify**: remove whitelist check, add auto-create user |
| `backend/Procfile` | Same path | Copy as-is |

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| next-auth v4 with `NEXTAUTH_SECRET` | next-auth v5 with `AUTH_SECRET` prefix | v5 beta | Env var naming changed |
| `pages/api/auth/[...nextauth].ts` (pages router) | `app/api/auth/[...nextauth]/route.ts` (app router) | Next.js 13+ | File location changed |
| Sync `params` in route handlers | `params` is now a Promise (must await) | Next.js 15+ | Must `await params` |
| `next/middleware` import | `auth()` wrapper from NextAuth | v5 beta | Middleware wraps NextAuth's auth function |

**Deprecated/outdated:**
- `NEXTAUTH_SECRET`: Still works but `AUTH_SECRET` is preferred in v5
- `NEXTAUTH_URL`: Still works but `AUTH_URL` is preferred in v5

## Open Questions

1. **Port allocation for tmgdocs**
   - What we know: TMG board uses 3010/3011. No ports assigned to tmgdocs yet.
   - What's unclear: Which exact ports to use.
   - Recommendation: Use `swarmify ports set tmgdocs --backend 3030 --frontend 3031` as part of Phase 1 setup.

2. **Google OAuth credentials**
   - What we know: TMG board uses Google OAuth credentials for themany.com domain.
   - What's unclear: Whether tmgdocs can share the same OAuth credentials or needs new ones.
   - Recommendation: Check `swarmify keys list tmg-board` for existing credentials. If the redirect URIs can be updated to include tmgdocs URLs, reuse them. Otherwise, new credentials needed from Google Cloud Console.

3. **PostgreSQL setup**
   - What we know: TMG board uses PostgreSQL both locally and on Railway.
   - What's unclear: Whether a local PostgreSQL instance exists with the right user/db for tmgdocs.
   - Recommendation: Plan includes a task to create the local database (`createdb tmg_docs`, etc.). On Railway, a new PostgreSQL addon will be needed.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (backend), none yet (frontend) |
| Config file | none -- Wave 0 |
| Quick run command | `cd backend && python -m pytest tests/ -x -q` |
| Full suite command | `cd backend && python -m pytest tests/ -v` |

### Phase Requirements to Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| AUTH-01 | Google OAuth sign-in works | manual-only | Manual: sign in with Google in browser | N/A |
| AUTH-02 | Non-themany.com users rejected | unit | `pytest tests/test_auth.py::test_domain_restriction -x` | Wave 0 |
| AUTH-03 | Unauthenticated redirect to login | integration | Manual: visit / without session, verify redirect | N/A |
| AUTH-04 | Session persists across refresh | manual-only | Manual: sign in, refresh page, verify still signed in | N/A |

**Note:** AUTH-01, AUTH-03, AUTH-04 are best verified via browser (Playwright) since they involve OAuth redirects and cookies. AUTH-02 domain restriction logic can be unit tested by testing the signIn callback directly in the backend (verifying the email domain check).

### Sampling Rate
- **Per task commit:** `cd backend && python -m pytest tests/ -x -q`
- **Per wave merge:** Full suite
- **Phase gate:** Manual Google OAuth flow test + backend tests green

### Wave 0 Gaps
- [ ] `backend/tests/test_auth.py` -- covers AUTH-02 domain restriction
- [ ] `backend/tests/conftest.py` -- shared fixtures (test DB session, test client)
- [ ] `backend/pytest.ini` or `pyproject.toml` -- pytest configuration
- [ ] Framework install: `pip install pytest httpx` -- pytest + async test client

## Sources

### Primary (HIGH confidence)
- TMG Board reference project at `/Users/amirhaque/Files/swarmify/agents/drew/tmg-board` -- all auth patterns, config, structure directly inspected
- TMG Board `frontend/package.json` -- exact version numbers verified
- TMG Board `frontend/src/lib/auth.ts` -- NextAuth.js 5 configuration with Google provider verified
- TMG Board `frontend/src/middleware.ts` -- auth middleware pattern verified
- TMG Board `backend/app/main.py` -- FastAPI setup with CORS, routers verified
- TMG Board `backend/app/api/auth.py` -- backend auth endpoints verified

### Secondary (MEDIUM confidence)
- [NextAuth.js v5 migration guide](https://authjs.dev/getting-started/migrating-to-v5) -- env variable naming, breaking changes
- [Auth.js environment variables](https://authjs.dev/guides/environment-variables) -- AUTH_SECRET requirement
- [NextAuth.js Google provider discussion #266](https://github.com/nextauthjs/next-auth/discussions/266) -- domain restriction via signIn callback
- [Auth.js Google provider reference](https://authjs.dev/reference/core/providers/google) -- hd parameter support
- [Railway monorepo deployment guide](https://docs.railway.com/guides/monorepo) -- deployment patterns

### Tertiary (LOW confidence)
- [Snyk: next-auth 5.0.0-beta.30 vulnerabilities](https://security.snyk.io/package/npm/next-auth/5.0.0-beta.30) -- email misdelivery vulnerability patched in this version

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- directly verified from working reference project
- Architecture: HIGH -- copying proven patterns from TMG board
- Pitfalls: HIGH -- identified from actual code inspection + known Next.js 15/16 changes
- Validation: MEDIUM -- manual browser testing required for OAuth flow; unit tests possible for domain check

**Research date:** 2026-03-13
**Valid until:** 2026-04-13 (stable -- versions locked to reference project)
