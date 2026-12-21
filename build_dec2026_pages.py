import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_JSON = os.path.join(BASE_DIR, "dec2026_candidates.json")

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

def escape_html(val):
    if not val:
        return ""
    return (str(val)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#39;"))

def safe_json_for_script(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False).replace("</", "<\\/")

def generate_profile_html(c):
    name = c["name"]
    title = c["jobTitle"]
    company = c["company"]
    project = c["project"]
    project_desc = c["projectDesc"]
    tools = c["tools"]
    resps = c["responsibilities"]
    week_tasks = c["weekTasks"]
    accent = "#10b981" if company == "BRIDGEPOINT CAREERS LLC" else "#38bdf8"
    accent_bg = "rgba(16,185,129,0.12)" if company == "BRIDGEPOINT CAREERS LLC" else "rgba(14,165,233,0.12)"
    accent_border = "rgba(16,185,129,0.35)" if company == "BRIDGEPOINT CAREERS LLC" else "rgba(56,189,248,0.35)"

    resp_lis = "\n".join(f"<li>{escape_html(r)}</li>" for r in resps)

    plan_json = {
        "name": name,
        "jobTitle": title,
        "company": company,
        "projectName": project,
        "projectDescription": project_desc,
        "tools": tools,
        "weeks": [
            {
                "week": w["week"],
                "dateRange": w["dateRange"],
                "task": week_tasks[w["week"] - 1],
            }
            for w in WEEKS_12_DEC
        ],
    }

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{escape_html(name)} — Dec 2026 Project Plan</title>
<link rel="stylesheet" href="../styles.css" />
<style>
.project-card-banner {{
  background: linear-gradient(135deg, {accent_bg}, rgba(4,107,210,0.10));
  border: 1px solid {accent_border};
  border-radius: 14px;
  padding: 24px;
  margin-bottom: 28px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.35);
}}
.project-card-eyebrow {{
  font-size: 11px;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  color: {accent};
  font-weight: 800;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  gap: 8px;
}}
.project-card-dot {{
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: {accent};
}}
.project-card-title {{
  font-size: 24px;
  font-weight: 700;
  color: #ffffff;
  margin: 0 0 10px 0;
  line-height: 1.3;
}}
.project-card-desc {{
  font-size: 14px;
  color: #e2e8f0;
  line-height: 1.6;
  margin: 0 0 16px 0;
}}
.project-card-tools {{
  font-size: 13px;
  color: #94a3b8;
  padding-top: 14px;
  border-top: 1px solid rgba(255,255,255,0.10);
}}
.project-card-tools strong {{
  color: {accent};
  font-weight: 700;
}}
.project-card-tools span {{
  color: #f8fafc;
  font-weight: 500;
}}
.week-card-box {{
  grid-column: span 3;
  background: var(--canvas-elevated);
  border: 1px solid var(--hairline);
  padding: 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border-radius: 12px;
  transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}}
.week-card-box:hover {{
  transform: translateY(-2px);
  border-color: {accent_border};
  box-shadow: var(--shadow-2);
}}
@media (max-width:1100px){{.week-card-box{{grid-column:span 4}}}}
@media (max-width:800px){{.week-card-box{{grid-column:span 6}}}}
@media (max-width:520px){{.week-card-box{{grid-column:span 12}}}}
.week-card-task {{
  font-size: 13px;
  color: #e2e8f0;
  line-height: 1.45;
  margin-top: 8px;
}}
.btn-copy-direct {{
  background: #0284c7;
  color: #ffffff;
  border: 1px solid #38bdf8;
  padding: 9px 14px;
  font-size: 12px;
  font-weight: 700;
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  width: 100%;
  margin-top: 14px;
  transition: background 0.15s ease, transform 0.12s ease;
}}
.btn-copy-direct:hover {{
  background: #0369a1;
  transform: translateY(-1px);
}}
.btn-view-details {{
  background: transparent;
  color: #94a3b8;
  border: none;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  cursor: pointer;
  padding: 8px 0 0 0;
  text-align: center;
  width: 100%;
}}
.btn-view-details:hover {{
  color: #f8fafc;
  text-decoration: underline;
}}
.toast-status {{
  margin-top: 14px;
  font-size: 13px;
  color: #34d399;
  min-height: 20px;
}}
</style>
</head>
<body>
<div class="topbar">
<div class="topbar-inner">
<div class="brand">
<div class="brand-mark"></div>
<a class="brand-title" href="../home.html">Back to Home</a>
<div class="brand-sub">Dec 2026 Cohort</div>
</div>
<a class="btn btn-outline" href="../home.html" style="height:40px;padding:10px 20px;font-size:13px;">Home</a>
</div>
</div>
<div class="wrap">
<section class="profile-hero">
<h1>{escape_html(name)}</h1>
<p class="title">{escape_html(title)}</p>
<div class="badge"><span class="dot" style="background:{accent};"></span>{escape_html(company)}</div>
</section>

<section class="content" style="padding-bottom:24px;">
<div class="project-card-banner">
  <div class="project-card-eyebrow">
    <span class="project-card-dot"></span>
    12-Week Project · Dec 21, 2026 – Mar 14, 2027
  </div>
  <h2 class="project-card-title">{escape_html(project)}</h2>
  <p class="project-card-desc">{escape_html(project_desc)}</p>
  <div class="project-card-tools">
    <strong>Tech Stack &amp; Tools:</strong> <span>{escape_html(tools)}</span>
  </div>
</div>

<h2>Roles &amp; Responsibilities</h2>
<ul class="list">
{resp_lis}
</ul>
</section>

<section class="section" id="weeks">
  <div class="section-head">
    <div>
      <p class="section-label">Plan · Dec 21, 2026 – Mar 14, 2027</p>
      <h2 class="section-title">Week 1–Week 12 Tasks</h2>
    </div>
    <div class="section-meta">Click <strong>Copy Week Email</strong> to copy any week's formatted assignment</div>
  </div>
  <div class="week-grid" id="weekGrid" aria-label="Weekly task navigation"></div>
  <div class="toast-status" id="pageStatus" aria-live="polite"></div>
</section>

<dialog class="modal" id="weekDialog" aria-labelledby="weekTitle" aria-describedby="weekMeta">
  <div class="modal-inner">
    <div class="modal-header">
      <div class="modal-headings">
        <p class="modal-label" id="weekMeta"></p>
        <h2 class="modal-title" id="weekTitle"></h2>
      </div>
      <div class="modal-actions">
        <button class="btn btn-primary modal-copy" type="button" id="copyBtn" aria-label="Copy week tasks to clipboard">Copy Email to Clipboard</button>
        <button class="btn btn-outline modal-close" type="button" id="closeBtn" aria-label="Close modal">Close</button>
      </div>
    </div>
    <div class="modal-body" id="modalBody"></div>
    <div class="modal-status" id="modalStatus" aria-live="polite"></div>
  </div>
</dialog>

<footer class="footer">Dec 2026 Cohort · {escape_html(name)} · {escape_html(company)}</footer>
</div>

<script>
const PLAN = {safe_json_for_script(plan_json)};

function escapeHtml(value) {{
  return String(value ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}}[c]));
}}

const grid = document.getElementById("weekGrid");
const dialog = document.getElementById("weekDialog");
const modalBody = document.getElementById("modalBody");
const weekTitle = document.getElementById("weekTitle");
const weekMeta = document.getElementById("weekMeta");
const modalStatus = document.getElementById("modalStatus");
const pageStatus = document.getElementById("pageStatus");
const copyBtn = document.getElementById("copyBtn");
const closeBtn = document.getElementById("closeBtn");

let activeWeek = null;
let closeTimer = null;

grid.innerHTML = (PLAN.weeks || []).map(w => `
  <div class="week-card-box">
    <div>
      <div class="week-num" style="color:{accent};">Week ${{w.week}}</div>
      <div class="week-sub" style="font-size:12px;color:#94a3b8;margin:4px 0 8px 0;">${{escapeHtml(w.dateRange)}}</div>
      <div class="week-card-task">${{escapeHtml(w.task)}}</div>
    </div>
    <div>
      <button class="btn-copy-direct" type="button" data-week-copy="${{w.week}}">
        Copy Week ${{w.week}} Email
      </button>
      <button class="btn-view-details" type="button" data-week-open="${{w.week}}">
        View Details &amp; Scope &rarr;
      </button>
    </div>
  </div>
`).join("");

function buildEmailPayload(w) {{
  const subject = `Week ${{w.week}} Task Assignment — ${{PLAN.name}} (${{w.dateRange}})`;
  const text = [
    `Subject: ${{subject}}`,
    "",
    `Team Member: ${{PLAN.name}} (${{PLAN.jobTitle}})`,
    `Company: ${{PLAN.company}}`,
    `Project: ${{PLAN.projectName}}`,
    `Schedule: Week ${{w.week}} (${{w.dateRange}})`,
    `Tech Stack & Tools: ${{PLAN.tools}}`,
    "",
    "Assigned Task:",
    `- ${{w.task}}`,
    "",
    "Project Context:",
    `${{PLAN.projectDescription}}`,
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

  const html = `<div style="font-family:Segoe UI,Arial,sans-serif;line-height:1.45;color:#111111;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#f0f5fa;padding:18px;"><tr><td align="left"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="640" style="max-width:640px;width:100%;background:#ffffff;border:1px solid #d1d5db;"><tr><td style="background:#046bd2;color:#ffffff;padding:18px;"><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;opacity:.92;">${{escapeHtml(PLAN.company)}} &mdash; Dec 2026 Cohort</div><div style="font-size:20px;font-weight:800;margin-top:6px;">${{escapeHtml(subject)}}</div><div style="font-size:13px;opacity:.92;margin-top:6px;">${{escapeHtml(PLAN.name)}} &middot; ${{escapeHtml(PLAN.jobTitle)}}</div></td></tr><tr><td style="padding:18px;"><div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Project</div><div style="font-size:15px;font-weight:700;color:#111111;margin-top:4px;">${{escapeHtml(PLAN.projectName)}}</div><div style="font-size:13px;color:#334155;margin-top:6px;">${{escapeHtml(PLAN.projectDescription)}}</div><div style="font-size:12px;color:#64748b;margin-top:8px;"><strong>Tools:</strong> ${{escapeHtml(PLAN.tools)}}</div><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border:1px solid #d1d5db;margin-top:14px;"><tr><td width="6" style="background:#046bd2;font-size:0;">&nbsp;</td><td style="padding:12px 14px;"><div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Week ${{w.week}} Task (${{escapeHtml(w.dateRange)}})</div><div style="font-size:14px;color:#111111;margin-top:6px;">${{escapeHtml(w.task)}}</div></td></tr></table><div style="margin-top:14px;font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#046bd2;font-weight:800;">Weekly Deliverables</div><ul style="margin:6px 0 0;padding-left:18px;font-size:13px;color:#334155;"><li>Short weekly update (5-10 lines): completed work, findings, and next week's plan</li><li>Work artifacts: repo link, notebooks, dashboards, docs, or screenshots</li><li>Risks/blockers: anything blocked and what support you need</li></ul><div style="margin-top:18px;"><div style="font-size:13px;color:#64748b;">Regards,</div><div style="font-size:14px;font-weight:800;color:#111111;margin-top:4px;">Project Lead</div><div style="font-size:13px;margin-top:2px;"><a href="mailto:mohan.gupta@ipeople-career.com" style="color:#046bd2;">mohan.gupta@ipeople-career.com</a></div></div></td></tr></table></td></tr></table></div>`;
  return {{ text, html }};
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

async function copyEmailForWeek(weekNum, btnElement) {{
  const w = (PLAN.weeks || []).find(x => x.week === weekNum);
  if (!w) return;
  try {{
    await copyRich(buildEmailPayload(w));
    if (btnElement) {{
      const originalText = btnElement.textContent;
      btnElement.textContent = "Copied!";
      btnElement.style.background = "#059669";
      btnElement.style.borderColor = "#10b981";
      setTimeout(() => {{
        btnElement.textContent = originalText;
        btnElement.style.background = "";
        btnElement.style.borderColor = "";
      }}, 2000);
    }}
    const msg = `Copied Week ${{w.week}} email for ${{PLAN.name}} to clipboard.`;
    if (modalStatus) modalStatus.textContent = msg;
    if (pageStatus) pageStatus.textContent = msg;
  }} catch (err) {{
    const msg = "Copy failed. Please copy manually.";
    if (modalStatus) modalStatus.textContent = msg;
    if (pageStatus) pageStatus.textContent = msg;
  }}
}}

function buildModal(w) {{
  return `
    <section class="modal-section">
      <p class="section-label">Scope &amp; Tooling</p>
      <h3 class="modal-h3">${{escapeHtml(PLAN.projectName || "Project Plan")}}</h3>
      <p class="modal-p">${{escapeHtml(PLAN.projectDescription || "")}}</p>
      <div class="modal-split">
        <div>
          <p class="modal-k">Assigned Member</p>
          <p class="modal-p">${{escapeHtml(PLAN.name)}} — ${{escapeHtml(PLAN.jobTitle)}}</p>
        </div>
        <div>
          <p class="modal-k">Tech Stack &amp; Tools</p>
          <p class="modal-p">${{escapeHtml(PLAN.tools || "—")}}</p>
        </div>
      </div>
    </section>
    <section class="modal-section">
      <p class="section-label">Week ${{w.week}} Focus (${{escapeHtml(w.dateRange)}})</p>
      <h3 class="modal-h3" style="line-height:1.4;">${{escapeHtml(w.task)}}</h3>
      <p class="modal-p" style="margin-top:10px;">Use <strong>Copy Email to Clipboard</strong> above to copy a formatted plain-text + HTML email template.</p>
    </section>
  `;
}}

function openModal(weekNum) {{
  const w = (PLAN.weeks || []).find(x => x.week === weekNum);
  if (!w) return;
  activeWeek = w;
  modalStatus.textContent = "";
  weekMeta.textContent = `${{PLAN.name}} · Week ${{w.week}} (${{w.dateRange}})`;
  weekTitle.textContent = `Week ${{w.week}} Task Assignment`;
  modalBody.innerHTML = buildModal(w);
  if (typeof dialog.showModal === "function") {{
    if (!dialog.open) dialog.showModal();
    dialog.classList.remove("is-closing");
    dialog.classList.add("is-open");
    closeBtn.focus();
  }}
}}

function closeModal() {{
  if (!dialog.open) return;
  dialog.classList.add("is-closing");
  dialog.classList.remove("is-open");
  if (closeTimer) window.clearTimeout(closeTimer);
  closeTimer = window.setTimeout(() => {{
    dialog.close();
    dialog.classList.remove("is-closing");
  }}, 160);
}}

grid.addEventListener("click", e => {{
  const copyBtnEl = e.target.closest("[data-week-copy]");
  if (copyBtnEl) {{
    copyEmailForWeek(Number(copyBtnEl.getAttribute("data-week-copy")), copyBtnEl);
    return;
  }}
  const openBtnEl = e.target.closest("[data-week-open]");
  if (openBtnEl) {{
    openModal(Number(openBtnEl.getAttribute("data-week-open")));
  }}
}});

closeBtn.addEventListener("click", closeModal);
dialog.addEventListener("cancel", e => {{ e.preventDefault(); closeModal(); }});
dialog.addEventListener("click", e => {{
  const r = dialog.getBoundingClientRect();
  const inside = r.top <= e.clientY && e.clientY <= r.bottom && r.left <= e.clientX && e.clientX <= r.right;
  if (!inside) closeModal();
}});

copyBtn.addEventListener("click", async () => {{
  if (!activeWeek) return;
  await copyEmailForWeek(activeWeek.week, copyBtn);
}});
</script>
</body>
</html>
"""

def main():
    with open(INPUT_JSON, "r", encoding="utf-8") as f:
        candidates = json.load(f)

    keep_files = {f"{c['slug']}.html" for c in candidates}
    dirs = [os.path.join(BASE_DIR, "profiles"), os.path.join(BASE_DIR, "new_stem", "profiles")]

    for d in dirs:
        os.makedirs(d, exist_ok=True)
        # Prune old profile HTML files not in dec2026_candidates.json
        removed = 0
        for fname in os.listdir(d):
            if fname.endswith(".html") and fname not in keep_files:
                os.remove(os.path.join(d, fname))
                removed += 1

        # Generate fresh December 2026 profile pages
        for c in candidates:
            content = generate_profile_html(c)
            with open(os.path.join(d, f"{c['slug']}.html"), "w", encoding="utf-8") as out:
                out.write(content)

        print(f"{d}: generated {len(candidates)} pages, removed {removed} old pages")

if __name__ == "__main__":
    main()
