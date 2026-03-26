# Roadmap: TMG Document Sharing

**Created:** 2026-03-13
**Phases:** 3
**Requirements covered:** 17/17

## Phase 1: Project Scaffolding + Google Auth

**Goal:** Deployable app with Google OAuth login restricted to themany.com

**Requirements:** AUTH-01, AUTH-02, AUTH-03, AUTH-04

**Plans:** 5 plans

Plans:
- [x] 01-01-PLAN.md — Backend config, DB session, User model, FastAPI app with health endpoint
- [x] 01-02-PLAN.md — Backend auth API endpoints + pytest test infrastructure
- [x] 01-03-PLAN.md — Frontend scaffolding: Next.js project, configs, CSS, UI components
- [ ] 01-04-PLAN.md — Frontend auth: NextAuth.js 5, Google OAuth, middleware, proxy, login/landing pages
- [ ] 01-05-PLAN.md — Integration verification: smoke tests + human OAuth flow verification

**Success Criteria:**
1. Next.js frontend and FastAPI backend run locally
2. User can sign in with Google and sees a landing page
3. Non-themany.com users are rejected
4. Session persists across refresh
5. Unauthenticated users redirected to login

**Approach:** Copy TMG board's auth setup (NextAuth.js 5 + FastAPI auth endpoints), strip out board-specific models/routes, set up PostgreSQL with just a users table.

---

## Phase 2: Folders + Document Management

**Goal:** Users can create folders, see documents listed, and manage basic CRUD

**Requirements:** FOLD-01, FOLD-02, FOLD-03, FOLD-04, DOC-02, DOC-05, DOC-06, UI-01, UI-03

**Success Criteria:**
1. User can create, rename, and delete folders
2. Folder list shows in compact sidebar
3. Documents within a folder are listed with metadata
4. User can delete a document
5. Layout is clean with compact sidebar and wide content area

**Approach:** Adapt TMG board's sidebar + document listing. Simplify the data model to just folders and documents (no versioning, no signing). Backend CRUD endpoints for both.

---

## Phase 3: HTML Upload + Full-Screen Viewer + Sharing

**Goal:** Users can drag-and-drop HTML files, view them full-screen, and share direct links

**Requirements:** DOC-01, DOC-03, DOC-04, UI-02

**Success Criteria:**
1. User can drag-and-drop an HTML file into a folder
2. HTML renders in a sandboxed iframe taking up most of the screen
3. User can copy a direct link to a document
4. Direct link works for any authenticated user
5. Files stored on local filesystem (Railway volume path)

**Approach:** Drag-and-drop upload component, sandboxed iframe viewer, copy-link button. File storage on filesystem with path stored in DB.

---

## Phase Summary

| # | Phase | Goal | Requirements | Criteria |
|---|-------|------|--------------|----------|
| 1 | Project Scaffolding + Google Auth | Deployable app with auth | AUTH-01-04 | 5 |
| 2 | Folders + Document Management | CRUD for folders and docs | FOLD-01-04, DOC-02,05,06, UI-01,03 | 5 |
| 3 | HTML Upload + Viewer + Sharing | Upload, view, share HTML files | DOC-01,03,04, UI-02 | 5 |
