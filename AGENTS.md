# AGENTS.md — Repository Context & Engineering Guide

This file documents the full structure, history, build pipeline, conventions, and known quirks of the `Prateek-N/brd` repository so any agent or contributor can understand what exists and modify it safely.

---

## 1. Purpose of the Repository

A static HTML/CSS/vanilla-JS portal plus Python generator scripts used to manage onboarding project plans, Business Requirements Documents (BRDs), weekly task breakdowns (6-week legacy and 12-week current cohort), and copy-pasteable weekly task email templates for two companies:

- **IPEOPLE CAREER LLC**
- **BRIDGEPOINT CAREERS LLC**

There is **no** Node.js build step, bundler, framework, or backend server. Generated HTML files are committed directly and served statically (with Vercel config in `vercel.json`).

---

## 2. Current Active Cohort — December 2026 (Dec 21, 2026 – Mar 14, 2027)

The active site (`home.html`, `new_stem/home.html`, `profiles/`, `new_stem/profiles/`) **only** contains the **38 candidates** from `../dec.xlsx`:

- **IPEOPLE CAREER LLC:** 17 members (`Ipeople December'26` sheet)
- **BRIDGEPOINT CAREERS LLC:** 21 members (`Bridgepoint December'26` sheet)
- All 38 candidates have **brand-new, unique 12-week projects** (distinct from previous Sept 14 / Sept New / Nov 2 / Aug cohorts).
- Data fixes applied in `generate_dec2026_projects.py`:
  - `Mary Shreeja Thumma`: replaced copy-pasted `.NET` bullets from `dec.xlsx` with proper Data Analyst responsibilities.
  - `Disha Revandkar`: replaced stray ML bullet (`Evaluate and optimize model performance...`) with a Software Engineer performance/reliability bullet.
  - `Ananya Gorre`: fixed `AI/ML enginner` → `AI/ML Engineer`.
  - `Siddardha Sai Muppala`: normalized `Java Developer Role` → `Java Developer`.
  - Normalized title casing (`Cloud Engineer`, `Data Analyst`, `Product Designer`, `.NET Full Stack Developer`, `Front End Developer`, `Product Manager - Growth & AI Experimentation`), fixed missing spaces (`highquality`, `AI-drivensolutions`, `AIdriven`), and parsed mixed newline `•`, inline `•`, and inline `- ` bullets cleanly.

---

## 3. Repository Structure

| Path | Description |
|---|---|
| `home.html` | Primary **December 2026** 12-week portal page. Tabs/filters: `All (38)`, `iPeople (17)`, `Bridgepoint (21)`, live search (name, role, project, tools), and Week 1–12 modal with **both** plain-text + rich HTML email copy (`ClipboardItem` + `execCommand` fallback). |
| `styles.css` | Shared dark-navy theme (`--canvas: #0b1220`, `--primary: #046bd2`, `--accent: #05ba46`) used by `home.html`, `aug-bridgepoint.html`, and all `profiles/*.html`. |
| `profiles/` (38 files) | Active **December 2026** candidate 12-week plan pages (`<slug>.html`). Old unused profiles were pruned (28 removed). Each page has a high-contrast project banner, responsibilities list, and 12 week cards with 1-click **Copy Week Email** (plain-text + rich HTML) and a scope modal. |
| `new_stem/` | **Exact byte-for-byte mirror** of root `home.html`, `styles.css`, `aug-bridgepoint*`, and all 38 `profiles/*.html`. Always keep root and `new_stem/` in sync when regenerating. |
| `generate_dec2026_projects.py` | **Active data generator** (portable `BASE_DIR`). Reads `../dec.xlsx`, applies approved data/typo fixes, assigns 38 brand-new 12-week projects, validates zero duplicates/fallbacks, and writes `dec2026_candidates.json`. |
| `dec2026_candidates.json` | Active dataset: 38 December 2026 candidates (17 iPeople, 21 Bridgepoint). |
| `build_dec2026_pages.py` | **Active profile generator** (portable `BASE_DIR`). Reads `dec2026_candidates.json`, **prunes** non-Dec `.html` files from both `profiles/` and `new_stem/profiles/`, and generates all 38 fresh profile pages in both folders. |
| `build_home_page.py` | **Active home page generator** (portable `BASE_DIR`). Reads `dec2026_candidates.json` and writes both `home.html` and `new_stem/home.html` (Dec 2026 only, complete card CSS, working active tab state, rich HTML clipboard copy). |
| `aug-bridgepoint.html`, `-data.js`, `-render.js` | Legacy Aug 10–Nov 1, 2026 Bridgepoint batch page (kept on disk, unlinked from `home.html`). |
| `interns/` (33 files), `new_interns/` (18 files) | Legacy Feb 2026 6-week intern pages + `testbench_detailed_guide.md` (kept on disk untouched). |
| `formbuilder/akanksha.html`, `akanksha_template.txt` | Legacy `FormBuilder` copies (kept on disk untouched). |
| `sept14_candidates.json`, `nov2_candidates.json`, `generate_sept14_projects.py`, `build_sept14_pages.py`, `build_nov2_pages.py`, old `*.xlsx`, `work_data.csv` | Legacy cohort data and scripts (kept on disk for reference; no longer rendered in `home.html`). |
| `vercel.json` | Still rewrites `/` → `/interns/aadharsh.html` and `/:name` → `/interns/:name` (kept untouched per user instruction). |

---

## 4. Cohort Evolution & Git History (Chronological)

1. **Feb 16, 2026 (`172a558`, `2f6d530`, `7f1b28a`)** — Created first 16 6-week intern pages under `interns/` (Feb 9 start) + `vercel.json`.
2. **Feb 23, 2026 (`4fb7f5e`, `af32f9c`, `58fc03b`)** — Added 16 Feb 23–Apr 5, 2026 intern pages in `new_interns/` and copied into `interns/`.
3. **Mar 18, 2026 (`c01f879`)** — Updated `interns/haindavi.html` for self-paced track and added `new_interns/testbench_detailed_guide.md`.
4. **Jun 1–23, 2026 (`71288f2`, `fc47e2e`, `01fab0d`)** — Introduced `new_stem/`, dark-navy theme, `formbuilder/`, company filters, and earlier Jun profiles.
5. **Aug 10, 2026 (`f0a2de5`)** — Added Aug 2026 Bridgepoint batch (`aug-bridgepoint*`).
6. **Sep 8, 2026 (`ef8a963` – `a827367`)** — Added Sept New (3) + Sept 14 cohort (27), 1-click Copy Week Email cards, and individual modal email buttons.
7. **Nov 2, 2026 (`205ffad`)** — Added Nov 2 starters (5) and improved profile project card contrast.
8. **Dec 21, 2026 (`b9029ed`)** — Replaced active site with **December 2026 cohort only** (38 candidates from `../dec.xlsx`, `Dec 21, 2026 – Mar 14, 2027`), created `generate_dec2026_projects.py`, `dec2026_candidates.json`, `build_dec2026_pages.py`, updated `build_home_page.py`, pruned 28 old profile HTMLs from both `profiles/` and `new_stem/profiles/`, fixed missing home card CSS, active tab styling, and added rich HTML + plain-text clipboard copy with `execCommand` fallback on `home.html` and all 38 profile pages. Legacy folders (`interns/`, `new_interns/`, `formbuilder/`, `aug-bridgepoint*`) and old JSON/scripts were preserved untouched. Pushed to `origin/main` (`205ffad..b9029ed`).

---

## 5. Data Schema (`dec2026_candidates.json`)

```json
{
  "name": "Full Name",
  "jobTitle": "Role Title",
  "company": "IPEOPLE CAREER LLC",
  "slug": "full-name",
  "project": "Project Title",
  "projectDesc": "1-2 sentence project description.",
  "tools": "Comma-separated tools/stack",
  "responsibilities": ["Bullet 1", "..."],
  "weekTasks": ["Week 1 task", "...", "Week 12 task"]
}
```
- `weekTasks` always has **12 elements** mapped to `WEEKS_12_DEC` (`Dec 21, 2026 – Mar 14, 2027`).
- `company` values: `"IPEOPLE CAREER LLC"` or `"BRIDGEPOINT CAREERS LLC"`.
- `slug` matches `profiles/<slug>.html` and `new_stem/profiles/<slug>.html`.

---

## 6. Rebuild Commands (PowerShell)

Run from the `brd/` directory:
```powershell
python generate_dec2026_projects.py
python build_dec2026_pages.py
python build_home_page.py
```

Quick sync check between root and `new_stem/`:
```powershell
Get-ChildItem profiles -File | ForEach-Object {
  $h1 = (Get-FileHash $_.FullName).Hash
  $h2 = (Get-FileHash "new_stem\profiles\$($_.Name)").Hash
  if ($h1 -ne $h2) { "MISMATCH: $($_.Name)" }
}
if ((Get-FileHash home.html).Hash -ne (Get-FileHash new_stem\home.html).Hash) { "MISMATCH: home.html" }
```

---

## 7. Remaining Legacy Quirks (Outside Active Dec 2026 Site)

- `generate_sept14_projects.py` (`f:\New Stem\...`) and `build_nov2_pages.py` (`d:\stem stuff\brd\...`) still have hardcoded paths from earlier machines.
- `vercel.json` still routes `/` → `/interns/aadharsh.html` and `/:name` → `/interns/:name`.
- `formbuilder/akanksha.html` has an invalid UTF-8 byte (`0xb7`); `interns/akanksha.html` has mojibake (`ï¿½`); `interns/aadharsh.html` has an unclosed `<ul>` in its BRD modal.
- `aug-bridgepoint-render.js` uses `Rajeev Gupta / rajeev.gupta@bridgepointcareers.com` and links to 3 profiles (`sai-manohar-palevar`, `shraddha-chandrakant-jathar`, `adarsh-mohanty`), two of which (`shraddha-chandrakant-jathar` and older Aug files like `prateek-nafde`, `viraj-almeida`) were pruned from `profiles/` as they are not in `dec.xlsx`.
