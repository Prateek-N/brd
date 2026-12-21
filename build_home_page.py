import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "dec2026_candidates.json"), "r", encoding="utf-8") as f:
    dec_candidates = json.load(f)

WEEKS_12_DEC = [
    {"week": 1, "dateRange": "Dec 21–Dec 27, 2026"},
    {"week": 2, "dateRange": "Dec 28, 2026–Jan 3, 2027"},
    {"week": 3, "dateRange": "Jan 4–Jan 10, 2027"},
    {"week": 4, "dateRange": "Jan 11–Jan 17, 2027"},
    {"week": 5, "dateRange": "Jan 18–Jan 24, 2027"},
    {"week": 6, "dateRange": "Jan 25–Jan 31, 2027"},
    {"week": 7, "dateRange": "Feb 1–Feb 7, 2027"},
    {"week": 8, "dateRange": "Feb 8–Feb 14, 2027"},
    {"week": 9, "dateRange": "Feb 15–Feb 21, 2027"},
    {"week": 10, "dateRange": "Feb 22–Feb 28, 2027"},
    {"week": 11, "dateRange": "Mar 1–Mar 7, 2027"},
    {"week": 12, "dateRange": "Mar 8–Mar 14, 2027"},
]

ipeople_count = sum(1 for c in dec_candidates if c["company"] == "IPEOPLE CAREER LLC")
bridgepoint_count = sum(1 for c in dec_candidates if c["company"] == "BRIDGEPOINT CAREERS LLC")
total_count = len(dec_candidates)

def safe_json_for_script(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False).replace("</", "<\\/")

html_template = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>December 2026 Cohort · 12-Week Project Plans</title>
<meta name="description" content="12-week project plans (Dec 21, 2026 – Mar 14, 2027) for all {total_count} team members across iPeople Career LLC and Bridgepoint Careers LLC." />
<link rel="stylesheet" href="styles.css" />
<style>
.tab-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  justify-content: flex-end;
}}
.tab-row .btn {{
  height: 40px;
  padding: 10px 18px;
  font-size: 12px;
  cursor: pointer;
}}
.tab-btn.is-active {{
  background: var(--primary);
  color: var(--ink);
  border-color: var(--primary);
  box-shadow: 0 0 0 1px rgba(56,189,248,0.28);
}}
.filter-bar {{
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}}
.search-box {{
  width: 100%;
  max-width: 380px;
  padding: 10px 16px;
  border-radius: 10px;
  border: 1px solid rgba(255,255,255,0.16);
  background: rgba(15,23,42,0.72);
  color: #f8fafc;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}}
.search-box::placeholder {{
  color: #64748b;
}}
.search-box:focus {{
  border-color: #38bdf8;
  box-shadow: 0 0 0 3px rgba(56,189,248,0.18);
}}
.filter-btns {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}}
.filter-btn {{
  padding: 7px 14px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.15);
  color: #cbd5e1;
  transition: all 0.18s;
}}
.filter-btn:hover {{
  border-color: rgba(56,189,248,0.5);
  color: #f8fafc;
}}
.filter-btn.active {{
  background: #0284c7;
  color: #ffffff;
  border-color: #38bdf8;
}}
.role-grid .role-card {{
  grid-column: span 6;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 20px;
  border-top: 3px solid #38bdf8;
}}
.role-grid .role-card.is-bridgepoint {{
  border-top-color: #10b981;
}}
@media (max-width:960px) {{
  .role-grid .role-card {{
    grid-column: span 12;
  }}
}}
.role-card-header {{
  display: flex;
  align-items: center;
  gap: 14px;
}}
.role-avatar {{
  width: 44px;
  height: 44px;
  min-width: 44px;
  border-radius: 12px;
  background: #0284c7;
  color: #ffffff;
  font-weight: 800;
  font-size: 14px;
  letter-spacing: 0.6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}}
.is-bridgepoint .role-avatar {{
  background: #059669;
}}
.role-card-name {{
  font-size: 18px;
  font-weight: 600;
  color: #f8fafc;
  line-height: 1.25;
}}
.role-card-title {{
  font-size: 13px;
  color: #cbd5e1;
  margin-top: 2px;
}}
.role-company-tag {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin-top: 4px;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.8px;
  text-transform: uppercase;
  color: #38bdf8;
}}
.is-bridgepoint .role-company-tag {{
  color: #34d399;
}}
.project-block {{
  margin: 16px 0 12px;
  padding: 14px;
  border-radius: 10px;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.08);
}}
.project-badge {{
  display: inline-block;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.7px;
  padding: 2px 8px;
  border-radius: 4px;
  background: rgba(56,189,248,0.14);
  color: #38bdf8;
  border: 1px solid rgba(56,189,248,0.28);
  margin-bottom: 8px;
}}
.is-bridgepoint .project-badge {{
  background: rgba(16,185,129,0.14);
  color: #34d399;
  border-color: rgba(16,185,129,0.28);
}}
.project-title {{
  font-size: 15px;
  font-weight: 700;
  color: #f8fafc;
  margin: 0 0 6px;
  line-height: 1.35;
}}
.project-desc {{
  font-size: 13px;
  color: #cbd5e1;
  margin: 0 0 10px;
  line-height: 1.5;
}}
.project-tools {{
  font-size: 12px;
  color: #94a3b8;
  line-height: 1.4;
}}
.project-tools strong {{
  color: #e2e8f0;
}}
.role-list {{
  margin: 0 0 14px;
  padding-left: 18px;
  font-size: 12.5px;
  color: #94a3b8;
  line-height: 1.5;
}}
.role-list li {{
  margin: 4px 0;
}}
.role-footer {{
  margin-top: auto;
  padding-top: 12px;
  border-top: 1px solid rgba(255,255,255,0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}}
.btn-sm {{
  height: 36px;
  padding: 8px 16px;
  font-size: 11px;
  letter-spacing: 1px;
  border-radius: 10px;
}}
.week-grid .week-btn {{
  padding: 18px;
}}
.week-cta {{
  margin-top: 12px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.6px;
  text-transform: uppercase;
  color: #38bdf8;
}}
.btn-copy-sm {{
  background: rgba(14,165,233,0.16);
  border: 1px solid rgba(56,189,248,0.42);
  color: #38bdf8;
  font-size: 12px;
  font-weight: 700;
  padding: 7px 12px;
  border-radius: 8px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: all 0.16s;
}}
.btn-copy-sm:hover {{
  background: #0284c7;
  color: #ffffff;
  border-color: #38bdf8;
}}
.empty-state {{
  grid-column: span 12;
  text-align: center;
  padding: 40px 24px;
  color: #94a3b8;
  background: var(--canvas-elevated);
  border: 1px dashed var(--hairline);
  border-radius: 14px;
}}
.modal-card-actions {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}}
@media (max-width:700px) {{
  .tab-row .btn {{ font-size: 10px; padding: 8px 12px; height: 36px; }}
  .modal-card-head {{ flex-direction: column; }}
}}
</style>
</head>
<body>
<div class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-mark"></div>
      <div class="brand-title">December 2026 Plans</div>
      <div class="brand-sub">Dec 21, 2026 – Mar 14, 2027</div>
    </div>
    <div class="tab-row" id="tabRow">
      <button class="tab-btn btn btn-outline is-active" data-company="all" type="button">All ({total_count})</button>
      <button class="tab-btn btn btn-outline" data-company="IPEOPLE CAREER LLC" type="button">iPeople ({ipeople_count})</button>
      <button class="tab-btn btn btn-outline" data-company="BRIDGEPOINT CAREERS LLC" type="button">Bridgepoint ({bridgepoint_count})</button>
    </div>
  </div>
</div>

<div class="wrap">
  <section class="hero" id="heroSection">
    <h1 id="heroTitle">December 2026 Cohort &amp; 12-Week Plans</h1>
    <p id="heroDesc">Fresh individual 12-week project assignments starting <strong>December 21, 2026</strong> through <strong>March 14, 2027</strong> for all <strong>{total_count}</strong> team members ({ipeople_count} iPeople Career LLC &middot; {bridgepoint_count} Bridgepoint Careers LLC). Review roles, project scopes, tools, and copy formatted weekly emails in one click.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="#projects-section">Browse Projects</a>
      <a class="btn btn-outline" href="#weeks-section">Weekly Schedule (W1–W12)</a>
    </div>
  </section>

  <section class="section" id="projects-section">
    <div class="section-head">
      <div>
        <p class="section-label">Active Cohort · Dec 21, 2026 – Mar 14, 2027</p>
        <h2 class="section-title">Team Members &amp; Projects</h2>
      </div>
      <div class="section-meta"><span id="candidateCount">{total_count}</span> team members</div>
    </div>

    <div class="filter-bar">
      <input type="text" id="searchInput" class="search-box" placeholder="Search by name, role, project, or tool..." aria-label="Search candidates" />
      <div class="filter-btns">
        <button class="filter-btn active" data-filter="all" type="button">All ({total_count})</button>
        <button class="filter-btn" data-filter="IPEOPLE CAREER LLC" type="button">iPeople ({ipeople_count})</button>
        <button class="filter-btn" data-filter="BRIDGEPOINT CAREERS LLC" type="button">Bridgepoint ({bridgepoint_count})</button>
      </div>
    </div>

    <div class="role-grid" id="projectsGrid" aria-label="December 2026 team member project cards"></div>
  </section>

  <section class="section" id="weeks-section">
    <div class="section-head">
      <div>
        <p class="section-label">Schedule · Dec 21, 2026 – Mar 14, 2027</p>
        <h2 class="section-title">Week 1–Week 12 Tasks</h2>
      </div>
      <div class="section-meta">Click any week to open individual assignments &amp; copy formatted emails</div>
    </div>
    <div class="week-grid" id="weekGrid" aria-label="December 2026 weekly tasks grid"></div>
  </section>

  <footer class="footer">December 2026 Project Portal · iPeople Career LLC &amp; Bridgepoint Careers LLC · {total_count} Team Members</footer>
</div>

<dialog class="modal" id="weekDialog" aria-labelledby="weekTitle" aria-describedby="weekMeta">
  <div class="modal-inner">
    <div class="modal-header">
      <div class="modal-headings">
        <p class="modal-label" id="weekMeta"></p>
        <h2 class="modal-title" id="weekTitle"></h2>
      </div>
      <div class="modal-actions">
        <button class="btn btn-primary modal-copy" type="button" id="copyBtn" aria-label="Copy cohort week tasks to clipboard">Copy All Shown</button>
        <button class="btn btn-outline modal-close" type="button" id="closeBtn" aria-label="Close modal">Close</button>
      </div>
    </div>
    <div class="modal-body" id="modalBody"></div>
    <div class="modal-status" id="modalStatus" aria-live="polite"></div>
  </div>
</dialog>

<script>
const CANDIDATES = {safe_json_for_script(dec_candidates)};
const WEEKS_12 = {safe_json_for_script(WEEKS_12_DEC)};

let currentCompanyFilter = "all";
let currentSearchQuery = "";
let activeWeekNum = null;
let closeTimer = null;

function escapeHtml(value) {{
  return String(value ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}}[c]));
}}

function getInitials(name) {{
  return String(name || "").trim().split(/\\s+/).map(w => w[0] || "").join("").slice(0, 2).toUpperCase();
}}

function getCompanyFiltered() {{
  if (currentCompanyFilter === "all") return CANDIDATES;
  return CANDIDATES.filter(c => c.company === currentCompanyFilter);
}}

function getVisibleCandidates() {{
  const q = currentSearchQuery.toLowerCase().trim();
  return getCompanyFiltered().filter(c => {{
    if (!q) return true;
    return (
      c.name.toLowerCase().includes(q) ||
      c.jobTitle.toLowerCase().includes(q) ||
      c.project.toLowerCase().includes(q) ||
      (c.tools || "").toLowerCase().includes(q)
    );
  }});
}}

function syncFilterControls(company) {{
  currentCompanyFilter = company;
  document.querySelectorAll(".tab-btn").forEach(btn => {{
    btn.classList.toggle("is-active", btn.dataset.company === company);
  }});
  document.querySelectorAll(".filter-btn").forEach(btn => {{
    btn.classList.toggle("active", btn.dataset.filter === company);
  }});
  renderProjects();
  renderWeeks();
}}

function renderProjects() {{
  const grid = document.getElementById("projectsGrid");
  const countEl = document.getElementById("candidateCount");
  const filtered = getVisibleCandidates();
  countEl.textContent = String(filtered.length);

  if (!filtered.length) {{
    grid.innerHTML = `<div class="empty-state">No team members match "<strong>${{escapeHtml(currentSearchQuery)}}</strong>".</div>`;
    return;
  }}

  grid.innerHTML = filtered.map(c => {{
    const isBp = c.company === "BRIDGEPOINT CAREERS LLC";
    const resps = c.responsibilities || [];
    const respPreview = resps.slice(0, 3).map(r => `<li>${{escapeHtml(r)}}</li>`).join("");
    const extraCount = Math.max(0, resps.length - 3);
    return `
      <article class="role-card ${{isBp ? "is-bridgepoint" : ""}}">
        <div>
          <div class="role-card-header">
            <div class="role-avatar">${{escapeHtml(getInitials(c.name))}}</div>
            <div>
              <div class="role-card-name">${{escapeHtml(c.name)}}</div>
              <div class="role-card-title">${{escapeHtml(c.jobTitle)}}</div>
              <div class="role-company-tag">${{escapeHtml(c.company)}}</div>
            </div>
          </div>
          <div class="project-block">
            <span class="project-badge">12-Week Project</span>
            <h3 class="project-title">${{escapeHtml(c.project)}}</h3>
            <p class="project-desc">${{escapeHtml(c.projectDesc)}}</p>
            <div class="project-tools"><strong>Tools:</strong> ${{escapeHtml(c.tools)}}</div>
          </div>
          <ul class="role-list">
            ${{respPreview}}
            ${{extraCount > 0 ? `<li style="color:#64748b;font-style:italic;">+ ${{extraCount}} more responsibilities on profile</li>` : ""}}
          </ul>
        </div>
        <div class="role-footer">
          <span style="font-size:11px;color:#64748b;text-transform:uppercase;letter-spacing:0.6px;">12 weekly tasks</span>
          <a class="btn btn-primary btn-sm" href="profiles/${{encodeURIComponent(c.slug)}}.html">Open Profile &amp; Tasks &rarr;</a>
        </div>
      </article>
    `;
  }}).join("");
}}

function renderWeeks() {{
  const grid = document.getElementById("weekGrid");
  const scopedCount = getCompanyFiltered().length;
  const label = currentCompanyFilter === "all"
    ? "Dec 2026 Cohort"
    : currentCompanyFilter === "IPEOPLE CAREER LLC"
      ? "iPeople Career LLC"
      : "Bridgepoint Careers LLC";

  grid.innerHTML = WEEKS_12.map(w => `
    <button class="week-btn" type="button" data-week="${{w.week}}" aria-haspopup="dialog" aria-controls="weekDialog">
      <div class="week-num">Week ${{w.week}}</div>
      <div class="week-tag">${{escapeHtml(label)}}</div>
      <div class="week-sub">${{escapeHtml(w.dateRange)}}</div>
      <div class="week-project">${{scopedCount}} Project Tasks</div>
      <div class="week-cta">Open Tasks &amp; Copy Emails &rarr;</div>
    </button>
  `).join("");
}}

function buildSingleEmailPayload(p, wInfo) {{
  const task = p.weekTasks[wInfo.week - 1] || "No task defined.";
  const subject = `Week ${{wInfo.week}} Task Assignment — ${{p.name}} (${{wInfo.dateRange}})`;
  const text = [
    `Subject: ${{subject}}`,
    "",
    `Team Member: ${{p.name}} (${{p.jobTitle}})`,
    `Company: ${{p.company}}`,
    `Project: ${{p.project}}`,
    `Schedule: Week ${{wInfo.week}} (${{wInfo.dateRange}})`,
    `Tech Stack & Tools: ${{p.tools}}`,
    "",
    "Assigned Task:",
    `- ${{task}}`,
    "",
    "Project Context:",
    `${{p.projectDesc}}`,
    "",
    "Weekly Deliverables:",
    "- Short weekly update (5-10 lines): completed work, findings, and next week's plan",
    "- Work artifacts: repo link, notebooks, dashboards, docs, or screenshots",
    "- Risks/blockers: anything blocked and what support you need",
    "",
    "Regards,",
    "Project Lead",
    "mohan.gupta@ipeople-career.com"
  ].join("\\n");

  const html = `<div style="font-family:Segoe UI,Arial,sans-serif;line-height:1.45;color:#111111;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#f0f5fa;padding:18px;"><tr><td align="left"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="640" style="max-width:640px;width:100%;background:#ffffff;border:1px solid #d1d5db;"><tr><td style="background:#046bd2;color:#ffffff;padding:18px;"><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;opacity:.92;">${{escapeHtml(p.company)}} &mdash; Dec 2026 Cohort</div><div style="font-size:20px;font-weight:800;margin-top:6px;">${{escapeHtml(subject)}}</div><div style="font-size:13px;opacity:.92;margin-top:6px;">${{escapeHtml(p.name)}} &middot; ${{escapeHtml(p.jobTitle)}}</div></td></tr><tr><td style="padding:18px;"><div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Project</div><div style="font-size:15px;font-weight:700;color:#111111;margin-top:4px;">${{escapeHtml(p.project)}}</div><div style="font-size:13px;color:#334155;margin-top:6px;">${{escapeHtml(p.projectDesc)}}</div><div style="font-size:12px;color:#64748b;margin-top:8px;"><strong>Tools:</strong> ${{escapeHtml(p.tools)}}</div><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border:1px solid #d1d5db;margin-top:14px;"><tr><td width="6" style="background:#046bd2;font-size:0;">&nbsp;</td><td style="padding:12px 14px;"><div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Week ${{wInfo.week}} Task (${{escapeHtml(wInfo.dateRange)}})</div><div style="font-size:14px;color:#111111;margin-top:6px;">${{escapeHtml(task)}}</div></td></tr></table><div style="margin-top:14px;font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Weekly Deliverables</div><ul style="margin:6px 0 0;padding-left:18px;font-size:13px;color:#334155;"><li>Short weekly update (5-10 lines): completed work, findings, and next week's plan</li><li>Work artifacts: repo link, notebooks, dashboards, docs, or screenshots</li><li>Risks/blockers: anything blocked and what support you need</li></ul><div style="margin-top:18px;"><div style="font-size:13px;color:#64748b;">Regards,</div><div style="font-size:14px;font-weight:800;color:#111111;margin-top:4px;">Project Lead</div><div style="font-size:13px;margin-top:2px;"><a href="mailto:mohan.gupta@ipeople-career.com" style="color:#046bd2;">mohan.gupta@ipeople-career.com</a></div></div></td></tr></table></td></tr></table></div>`;
  return {{ text, html }};
}}

function buildCohortEmailPayload(list, wInfo) {{
  const cohortTitle = currentCompanyFilter === "all"
    ? "December 2026 Cohort (iPeople Career LLC & Bridgepoint Careers LLC)"
    : currentCompanyFilter;
  const subject = `Week ${{wInfo.week}} Tasks — ${{cohortTitle}} (${{wInfo.dateRange}})`;
  const lines = [
    `Subject: ${{subject}}`,
    "",
    `Week ${{wInfo.week}}: ${{wInfo.dateRange}}`,
    `Cohort: ${{cohortTitle}}`,
    `Team Members: ${{list.length}}`,
    "",
    "Individual Tasks:"
  ];
  list.forEach(c => {{
    lines.push("");
    lines.push(`${{c.name}} — ${{c.jobTitle}} (${{c.company}})`);
    lines.push(`Project: ${{c.project}}`);
    lines.push(`Task: ${{c.weekTasks[wInfo.week - 1] || "No task defined."}}`);
    lines.push(`Tools: ${{c.tools}}`);
  }});
  lines.push("", "Regards,", "Project Lead", "mohan.gupta@ipeople-career.com");

  const rows = list.map(c => `<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border:1px solid #d1d5db;margin-top:10px;"><tr><td width="6" style="background:${{c.company === "BRIDGEPOINT CAREERS LLC" ? "#059669" : "#046bd2"}};font-size:0;">&nbsp;</td><td style="padding:12px 14px;"><div style="font-size:15px;font-weight:800;color:#111111;">${{escapeHtml(c.name)}}</div><div style="font-size:12px;color:#64748b;margin-top:2px;">${{escapeHtml(c.jobTitle)}} &middot; ${{escapeHtml(c.company)}}</div><div style="font-size:13px;color:#046bd2;font-weight:600;margin-top:4px;">${{escapeHtml(c.project)}}</div><div style="font-size:13px;color:#334155;margin-top:6px;"><strong>Week ${{wInfo.week}} Task:</strong> ${{escapeHtml(c.weekTasks[wInfo.week - 1] || "No task defined.")}}</div><div style="font-size:12px;color:#94a3b8;margin-top:6px;">Tools: ${{escapeHtml(c.tools)}}</div></td></tr></table>`).join("");
  const html = `<div style="font-family:Segoe UI,Arial,sans-serif;line-height:1.45;color:#111111;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#f0f5fa;padding:18px;"><tr><td align="left"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="680" style="max-width:680px;width:100%;background:#ffffff;border:1px solid #d1d5db;"><tr><td style="background:#046bd2;color:#ffffff;padding:18px;"><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;opacity:.92;">${{escapeHtml(cohortTitle)}}</div><div style="font-size:20px;font-weight:800;margin-top:6px;">${{escapeHtml(subject)}}</div></td></tr><tr><td style="padding:18px;">${{rows}}<div style="margin-top:18px;"><div style="font-size:13px;color:#64748b;">Regards,</div><div style="font-size:14px;font-weight:800;color:#111111;margin-top:4px;">Project Lead</div><div style="font-size:13px;margin-top:2px;"><a href="mailto:mohan.gupta@ipeople-career.com" style="color:#046bd2;">mohan.gupta@ipeople-career.com</a></div></div></td></tr></table></td></tr></table></div>`;
  return {{ text: lines.join("\\n"), html }};
}}

async function copyRich({{ text, html }}) {{
  if (navigator.clipboard && typeof navigator.clipboard.write === "function" && window.ClipboardItem && html) {{
    await navigator.clipboard.write([new ClipboardItem({{
      "text/plain": new Blob([text], {{ type: "text/plain" }}),
      "text/html": new Blob([html], {{ type: "text/html" }})
    }})]);
    return;
  }}
  if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {{
    await navigator.clipboard.writeText(text);
    return;
  }}
  const ta = document.createElement("textarea");
  ta.value = text;
  ta.setAttribute("readonly", "");
  ta.style.cssText = "position:fixed;top:0;left:0;width:1px;height:1px;opacity:0";
  document.body.appendChild(ta);
  ta.focus(); ta.select();
  const ok = document.execCommand("copy");
  document.body.removeChild(ta);
  if (!ok) throw new Error("Copy failed");
}}

const dialog = document.getElementById("weekDialog");
const modalBody = document.getElementById("modalBody");
const weekTitle = document.getElementById("weekTitle");
const weekMeta = document.getElementById("weekMeta");
const modalStatus = document.getElementById("modalStatus");
const copyBtn = document.getElementById("copyBtn");
const closeBtn = document.getElementById("closeBtn");

function buildModalContent(weekNum) {{
  const wInfo = WEEKS_12.find(w => w.week === weekNum);
  const list = getCompanyFiltered();
  const scopeLabel = currentCompanyFilter === "all"
    ? `All December 2026 Members (${{list.length}})`
    : `${{currentCompanyFilter}} (${{list.length}})`;

  const peopleBlocks = list.map(c => {{
    const task = c.weekTasks[weekNum - 1] || "No task configured.";
    return `
      <section class="modal-card">
        <div class="modal-card-head">
          <div>
            <h3 class="modal-card-title">${{escapeHtml(c.name)}}</h3>
            <p class="modal-card-sub">${{escapeHtml(c.jobTitle)}} &middot; ${{escapeHtml(c.company)}}</p>
          </div>
          <div class="modal-card-actions">
            <button class="btn-copy-sm copy-person-btn" type="button" data-slug="${{escapeHtml(c.slug)}}">
              Copy ${{escapeHtml(c.name.split(" ")[0])}}'s Email
            </button>
            <a class="btn btn-outline btn-sm" href="profiles/${{encodeURIComponent(c.slug)}}.html">Profile &rarr;</a>
          </div>
        </div>
        <p class="modal-k" style="margin:6px 0 4px;">Project</p>
        <p class="modal-p" style="margin:0 0 10px;font-weight:700;color:#38bdf8;">${{escapeHtml(c.project)}}</p>
        <p class="modal-k" style="margin:0 0 4px;">Week ${{weekNum}} Task (${{escapeHtml(wInfo ? wInfo.dateRange : "")}})</p>
        <ul class="modal-list"><li>${{escapeHtml(task)}}</li></ul>
      </section>
    `;
  }}).join("");

  return `
    <section class="modal-section">
      <p class="section-label">Cohort Schedule</p>
      <h3 class="modal-h3">Week ${{weekNum}} Tasks &middot; ${{escapeHtml(wInfo ? wInfo.dateRange : "")}}</h3>
      <p class="modal-p">${{escapeHtml(scopeLabel)}} — copy all shown assignments using the button above, or copy an individual formatted email on any card.</p>
    </section>
    <section class="modal-section">
      <p class="section-label">Individual Assignments</p>
      ${{peopleBlocks}}
    </section>
  `;
}}

function openWeek(weekNum) {{
  activeWeekNum = weekNum;
  const wInfo = WEEKS_12.find(w => w.week === weekNum);
  if (!wInfo) return;
  const list = getCompanyFiltered();
  modalStatus.textContent = "";
  weekMeta.textContent = `Dec 2026 Cohort · ${{wInfo.dateRange}} · ${{list.length}} members`;
  weekTitle.textContent = `Week ${{weekNum}} Individual Tasks`;
  modalBody.innerHTML = buildModalContent(weekNum);

  modalBody.querySelectorAll(".copy-person-btn").forEach(btn => {{
    btn.addEventListener("click", async () => {{
      const person = CANDIDATES.find(p => p.slug === btn.dataset.slug);
      if (!person) return;
      try {{
        await copyRich(buildSingleEmailPayload(person, wInfo));
        const original = btn.textContent;
        btn.textContent = "Copied!";
        btn.style.background = "#059669";
        btn.style.borderColor = "#10b981";
        btn.style.color = "#ffffff";
        modalStatus.textContent = `Copied Week ${{weekNum}} email for ${{person.name}}.`;
        setTimeout(() => {{
          btn.textContent = original;
          btn.style.background = "";
          btn.style.borderColor = "";
          btn.style.color = "";
        }}, 2000);
      }} catch (err) {{
        modalStatus.textContent = "Copy failed. Please copy manually.";
      }}
    }});
  }});

  if (typeof dialog.showModal === "function") {{
    if (!dialog.open) dialog.showModal();
    dialog.classList.remove("is-closing");
    dialog.classList.add("is-open");
    closeBtn.focus();
  }}
}}

function closeWeek() {{
  if (!dialog.open) return;
  dialog.classList.add("is-closing");
  dialog.classList.remove("is-open");
  if (closeTimer) window.clearTimeout(closeTimer);
  closeTimer = window.setTimeout(() => {{
    dialog.close();
    dialog.classList.remove("is-closing");
  }}, 160);
}}

document.getElementById("weekGrid").addEventListener("click", e => {{
  const btn = e.target.closest("[data-week]");
  if (!btn) return;
  openWeek(Number(btn.getAttribute("data-week")));
}});

closeBtn.addEventListener("click", closeWeek);
dialog.addEventListener("cancel", e => {{ e.preventDefault(); closeWeek(); }});
dialog.addEventListener("click", e => {{
  const r = dialog.getBoundingClientRect();
  const inside = r.top <= e.clientY && e.clientY <= r.bottom && r.left <= e.clientX && e.clientX <= r.right;
  if (!inside) closeWeek();
}});

copyBtn.addEventListener("click", async () => {{
  if (!activeWeekNum) return;
  const wInfo = WEEKS_12.find(w => w.week === activeWeekNum);
  const list = getCompanyFiltered();
  try {{
    await copyRich(buildCohortEmailPayload(list, wInfo));
    modalStatus.textContent = `Copied Week ${{activeWeekNum}} email for ${{list.length}} members.`;
  }} catch (err) {{
    modalStatus.textContent = "Copy failed. Please copy manually.";
  }}
}});

document.querySelectorAll(".tab-btn").forEach(btn => {{
  btn.addEventListener("click", () => syncFilterControls(btn.dataset.company));
}});

document.querySelectorAll(".filter-btn").forEach(btn => {{
  btn.addEventListener("click", () => syncFilterControls(btn.dataset.filter));
}});

document.getElementById("searchInput").addEventListener("input", e => {{
  currentSearchQuery = e.target.value;
  renderProjects();
}});

syncFilterControls("all");
</script>
</body>
</html>
"""

for out_path in [
    os.path.join(BASE_DIR, "home.html"),
    os.path.join(BASE_DIR, "new_stem", "home.html"),
]:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_template)

print(f"Updated home.html and new_stem/home.html for Dec 2026 cohort ({total_count} members: {ipeople_count} iPeople, {bridgepoint_count} Bridgepoint).")
