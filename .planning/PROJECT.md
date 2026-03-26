# TMG Document Sharing

## What This Is

A lightweight document sharing app for TMG (The Many Group). Authenticated users can organize HTML documents into folders, drag-and-drop upload HTML files, view them near full-screen in-browser, and share direct links. Access is restricted to the themany.com Google domain.

## Core Value

Users can quickly share and view HTML documents with their team via a clean, full-screen viewer with direct links — no friction beyond Google login.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] Google OAuth login restricted to themany.com domain
- [ ] Folder management — create, rename, delete folders (one level deep)
- [ ] HTML document upload via drag-and-drop into folders
- [ ] Near full-screen HTML document viewer (minimal left nav)
- [ ] Direct shareable links to specific documents (auth-gated)
- [ ] Any authenticated user can create folders and upload files
- [ ] Document listing within folders
- [ ] File metadata (name, upload date, uploaded by)

### Out of Scope

- Nested folders — one level deep is sufficient for now
- S3 storage — files stored on Railway volume
- DocuSign / e-signatures — not needed
- Role-based permissions (admin/chair/member) — everyone has equal access
- Meetings, decisions, ideas — board-specific features not carried over
- Document versioning — single version per file for now
- Non-HTML file types — HTML only for now

## Context

- Based on the TMG board project (midlifedad/tmg-board) which uses Next.js 16 + FastAPI + Google OAuth
- TMG board has a comprehensive document section with versioning, signing, and permissions — we're stripping this down to just folder + HTML viewing
- TMG board uses NextAuth.js 5 beta with Google provider and X-User-Email header auth pattern via API proxy
- Production will be on Railway with volume storage for uploaded files
- Same Google OAuth credentials / domain as TMG board (themany.com)

## Constraints

- **Stack**: Next.js + FastAPI + PostgreSQL (match TMG board stack for consistency)
- **Auth**: Google OAuth via NextAuth.js, restricted to themany.com domain
- **Storage**: Railway volume (local filesystem), not S3
- **Deployment**: Railway.app

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Reuse TMG board stack (Next.js + FastAPI) | Consistency across TMG apps, proven patterns | -- Pending |
| Flat folder structure (one level) | Simplicity, can add nesting later | -- Pending |
| All users equal (no roles) | Small team, everyone needs same access | -- Pending |
| Railway volume for file storage | Simple, no S3 setup needed | -- Pending |
| HTML-only documents | Core use case is sharing HTML reports/docs | -- Pending |

---
*Last updated: 2026-03-13 after initialization*
