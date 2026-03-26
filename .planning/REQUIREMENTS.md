# Requirements: TMG Document Sharing

**Defined:** 2026-03-13
**Core Value:** Users can quickly share and view HTML documents with their team via a clean, full-screen viewer with direct links

## v1 Requirements

### Authentication

- [x] **AUTH-01**: User can sign in with Google OAuth
- [x] **AUTH-02**: Only themany.com domain users can access the app
- [x] **AUTH-03**: Unauthenticated users are redirected to login page
- [x] **AUTH-04**: User session persists across browser refresh

### Folders

- [ ] **FOLD-01**: User can create a folder with a name
- [ ] **FOLD-02**: User can rename a folder
- [ ] **FOLD-03**: User can delete a folder (and its documents)
- [ ] **FOLD-04**: User can see list of all folders

### Documents

- [ ] **DOC-01**: User can drag-and-drop an HTML file into a folder to upload it
- [ ] **DOC-02**: User can see list of documents within a folder
- [ ] **DOC-03**: User can view an HTML document near full-screen (minimal left nav)
- [ ] **DOC-04**: User can copy a direct shareable link to a document
- [ ] **DOC-05**: User can delete a document
- [ ] **DOC-06**: User can see document metadata (name, upload date, uploaded by)

### Layout

- [ ] **UI-01**: Sidebar navigation showing folder tree (compact, not wide)
- [ ] **UI-02**: Main content area takes up most of the screen
- [ ] **UI-03**: Responsive enough for desktop use

## v2 Requirements

### Documents
- **DOC-07**: User can rename a document
- **DOC-08**: User can move a document between folders
- **DOC-09**: User can upload non-HTML files (PDF, images)

### Folders
- **FOLD-05**: Nested folders (multiple levels deep)

### Admin
- **ADM-01**: Admin can manage allowed users beyond domain restriction

## Out of Scope

| Feature | Reason |
|---------|--------|
| Document versioning | Single version sufficient for now |
| E-signatures / DocuSign | Not needed for doc sharing |
| Role-based permissions | Everyone has equal access |
| Meetings, decisions, ideas | Board-specific features |
| S3 storage | Railway volume is sufficient |
| Real-time collaboration | Just viewing, not editing |
| Search within documents | Can add later if needed |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| AUTH-01 | Phase 1 | Complete |
| AUTH-02 | Phase 1 | Complete |
| AUTH-03 | Phase 1 | Complete |
| AUTH-04 | Phase 1 | Complete |
| FOLD-01 | Phase 2 | Pending |
| FOLD-02 | Phase 2 | Pending |
| FOLD-03 | Phase 2 | Pending |
| FOLD-04 | Phase 2 | Pending |
| DOC-01 | Phase 3 | Pending |
| DOC-02 | Phase 2 | Pending |
| DOC-03 | Phase 3 | Pending |
| DOC-04 | Phase 3 | Pending |
| DOC-05 | Phase 2 | Pending |
| DOC-06 | Phase 2 | Pending |
| UI-01 | Phase 2 | Pending |
| UI-02 | Phase 3 | Pending |
| UI-03 | Phase 2 | Pending |

**Coverage:**
- v1 requirements: 17 total
- Mapped to phases: 17
- Unmapped: 0

---
*Requirements defined: 2026-03-13*
*Last updated: 2026-03-26 after plan 01-02 completion (AUTH-01, AUTH-02 complete)*
