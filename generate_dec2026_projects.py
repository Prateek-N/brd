import json
import os
import re
import openpyxl

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_PATH = os.path.join(BASE_DIR, "..", "dec.xlsx")
OUTPUT_JSON = os.path.join(BASE_DIR, "dec2026_candidates.json")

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

TITLE_FIXES = {
    "AI/ML enginner": "AI/ML Engineer",
    "Java Developer Role": "Java Developer",
    "Cloud engineer": "Cloud Engineer",
    "Data analyst": "Data Analyst",
    "Product designer": "Product Designer",
    ".Net full stack developer": ".NET Full Stack Developer",
    "Front end developer": "Front End Developer",
    "Product Manager - Growth & AI experimentation": "Product Manager - Growth & AI Experimentation",
}

TEXT_FIXES = {
    "highquality": "high-quality",
    "AI-drivensolutions": "AI-driven solutions",
    "AIdriven": "AI-driven",
}

# Approved replacement for Mary Shreeja Thumma (whose row in dec.xlsx mistakenly had .NET bullets)
MARY_DATA_ANALYST_RESPS = [
    "Collect, clean, and analyze large datasets from multiple sources to identify trends, patterns, and actionable insights that support business decision-making.",
    "Develop and maintain interactive dashboards and reports using tools such as Power BI, Tableau, or Excel.",
    "Perform exploratory data analysis (EDA) to evaluate data quality, identify anomalies, and ensure accuracy of insights.",
    "Collaborate with cross-functional teams including business, marketing, finance, and IT to understand requirements and translate them into analytical solutions.",
    "Use SQL and Python/R for data extraction, transformation, and analysis to support various business initiatives.",
    "Generate periodic performance reports and key metrics (KPIs) to track business growth and operational efficiency.",
]

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"['’]", "", text)
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")

def clean_text(val):
    s = str(val or "").replace("\xa0", " ").replace("\t", " ")
    for bad, good in TEXT_FIXES.items():
        s = s.replace(bad, good)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def parse_responsibilities(raw, slug):
    if slug == "mary-shreeja-thumma":
        return list(MARY_DATA_ANALYST_RESPS)

    text = str(raw or "").replace("\xa0", " ").replace("\t", " ").strip()
    for bad, good in TEXT_FIXES.items():
        text = text.replace(bad, good)

    # First check bullet-delimited text (•)
    if "•" in text:
        parts = [clean_text(p) for p in text.split("•")]
        items = [p for p in parts if len(p) > 8]
    elif re.search(r"(?:^|\s)-\s+", text):
        parts = re.split(r"(?:^|\n|\s)-\s+", text)
        items = [clean_text(p) for p in parts if len(clean_text(p)) > 8]
    else:
        items = [clean_text(p) for p in text.splitlines() if len(clean_text(p)) > 8]

    # Fix stray ML boilerplate in Disha Revandkar's Software Engineer row
    if slug == "disha-revandkar":
        items = [
            "Review system requirements and optimize application performance, memory usage, and reliability."
            if "Evaluate and optimize model performance" in item else item
            for item in items
        ]

    # Ensure clean trailing punctuation consistency
    cleaned = []
    for item in items:
        item = item.strip()
        if item and not item.endswith((".", "!", "?")):
            item += "."
        cleaned.append(item)
    return cleaned

PROJECT_TEMPLATES = {
    # ══════════════════════════════════════════════════════════════════════════
    # IPEOPLE CAREER LLC (17 candidates)
    # ══════════════════════════════════════════════════════════════════════════
    "mary-shreeja-thumma": {
        "project": "HR Attrition & Workforce Planning Analytics Suite",
        "projectDesc": "Analyze employee demographics, compensation bands, overtime, and satisfaction survey records to uncover attrition drivers and deliver an executive HR workforce dashboard with retention recommendations.",
        "tools": "SQL (PostgreSQL / SQLite), Python (pandas, seaborn), Power BI Desktop, Excel, Kaggle IBM HR Dataset, GitHub",
        "tasks": [
            "Download the IBM HR Analytics Attrition dataset, define business questions, and build a complete data dictionary covering all 35 columns.",
            "Audit data quality in Python: remove constant/redundant fields, check duplicates, validate numeric ranges, and export a clean master table.",
            "Load cleaned HR records into SQLite/PostgreSQL and write SQL queries summarizing headcount, turnover rate, and tenure by department and job role.",
            "Perform exploratory data analysis on attrition vs. overtime, commute distance, years since last promotion, and work-life balance ratings.",
            "Analyze compensation equity by comparing salary bands across job levels, departments, and tenure cohorts using box plots and percentile tables.",
            "Build employee tenure and flight-risk cohorts to flag high-turnover roles and manager spans of control requiring attention.",
            "Compute core HR KPIs (Annualized Attrition Rate, Regrettable Loss %, Promotion Velocity, Average Tenure) and validate formulas in Excel.",
            "Design an interactive Power BI HR Executive Dashboard with department/role slicers, attrition heatmaps, and compensation drill-downs.",
            "Run correlation and driver analysis in Python (logistic regression feature weights) to rank the top factors influencing voluntary exits.",
            "Execute reconciliation checks ensuring Power BI KPI cards match SQL aggregate totals across every department filter.",
            "Write a 3-page HR Insights & Retention Strategy Report quantifying cost of attrition and 4 data-backed policy recommendations.",
            "Polish dashboard visuals, write a clear README and data refresh guide, and publish the complete package to GitHub with a 5-minute walkthrough.",
        ],
    },
    "durga-phani-vikas-telu": {
        "project": "Healthcare Claims Cost & Readmission KPI Analytics",
        "projectDesc": "Build a repeatable analytics pipeline and multi-page Power BI suite to monitor hospital inpatient claims, length of stay, diagnosis cost trends, and 30-day readmission rates.",
        "tools": "Python (pandas, numpy), SQL, Power BI Desktop (DAX), Excel, Public CMS/Kaggle Healthcare Dataset, GitHub",
        "tasks": [
            "Define analytics scope, source a public hospital readmission and claims dataset, and document column definitions and privacy masking rules.",
            "Run data profiling to check missing admission fields, invalid ICD/diagnosis codes, duplicate claim IDs, and extreme cost outliers.",
            "Build a modular Python cleaning pipeline that standardizes diagnosis categories, discharge statuses, and claim date fields.",
            "Design a star-schema SQL model (FactClaims, DimPatient, DimFacility, DimDiagnosis, DimDate) optimized for BI reporting.",
            "Write SQL analytical queries measuring 30-day readmission rate, average length of stay (ALOS), and cost per discharge by specialty.",
            "Author DAX measures for rolling 3-month readmission trends, YoY cost variance, high-cost outlier counts, and readmission risk ratios.",
            "Build a 3-page Power BI report: Executive Overview, Cost Variance Drivers, and Facility Readmission Benchmarking.",
            "Conduct root-cause drill-downs on top 10 diagnosis groups driving excess readmissions and avoidable claim spend.",
            "Create automated Python validation checks reconciling staged CSV rows, SQL warehouse tables, and dashboard summary totals.",
            "Run a stakeholder usability review checklist on slicer interactions, color contrast, mobile layout, and DAX query speed.",
            "Compile an executive slide deck and analytical brief outlining cost-saving opportunities and clinical follow-up recommendations.",
            "Package Python scripts, SQL DDL/queries, DAX measure dictionary, and Power BI exports into a documented GitHub repository.",
        ],
    },
    "pooja-nigam": {
        "project": "Hybrid RAG Document Q&A & Citation Verification Assistant",
        "projectDesc": "Design, evaluate, and containerize a retrieval-augmented generation (RAG) service that indexes policy/technical PDFs, answers user questions with grounded inline citations, and guards against hallucinations.",
        "tools": "Python, FastAPI, Sentence-Transformers, FAISS / ChromaDB, PyMuPDF, Streamlit, Docker, GitHub",
        "tasks": [
            "Define use case, collect a curated corpus of public technical/policy PDFs, and design a 30-question gold evaluation benchmark with ground-truth citations.",
            "Build a document ingestion pipeline that extracts text, strips headers/footers, preserves page metadata, and splits content with overlapping semantic chunks.",
            "Generate dense embeddings with Sentence-Transformers and store vectors + metadata in a persistent local ChromaDB or FAISS index.",
            "Implement hybrid retrieval combining BM25 keyword search and vector similarity with Reciprocal Rank Fusion (RRF).",
            "Build the RAG answer synthesis module that prompts an LLM (or local open-weights model) to return grounded answers with strict page-level citations.",
            "Add confidence scoring, unsupported-claim detection, and safe 'insufficient context' refusal behavior to minimize hallucinations.",
            "Expose ingestion, search, and Q&A endpoints via FastAPI with Pydantic schema validation, rate limiting, and structured request logging.",
            "Evaluate retrieval precision@k, recall@k, citation faithfulness, and end-to-end latency across the 30-question benchmark; tune chunk size and top-k.",
            "Build a clean Streamlit UI allowing users to upload PDFs, ask questions, inspect retrieved source snippets, and give thumbs-up/down feedback.",
            "Add prompt-injection sanitization, PII redaction checks, and automated pytest coverage for chunking, retrieval, and API routes.",
            "Containerize the backend and UI with Docker Compose and write a model/system card covering limitations, bias, and safety controls.",
            "Finalize README, architecture diagram, benchmark results report, and demo recording; push the completed project to GitHub.",
        ],
    },
    "disha-revandkar": {
        "project": "Collaborative API Documentation & Webhook Testing Sandbox",
        "projectDesc": "Build a full-stack developer utility for importing OpenAPI specs, organizing endpoint collections, executing live HTTP requests, and inspecting mocked webhook payloads in real time.",
        "tools": "TypeScript, Node.js / Express, React (Vite), PostgreSQL / SQLite, Vitest, Docker, GitHub Actions",
        "tasks": [
            "Define functional requirements, architecture diagram, and relational schema for workspaces, collections, requests, environments, and webhook logs.",
            "Scaffold the monorepo (Express API + React Vite frontend) with TypeScript strict mode, ESLint, Prettier, and environment config.",
            "Implement database migrations and CRUD REST APIs for workspaces, folders, saved requests, and reusable environment variables.",
            "Build a secure backend HTTP proxy runner that executes user-configured API requests with timeout limits and SSRF protection.",
            "Add OpenAPI/Swagger JSON import parsing to automatically populate endpoint collections, headers, and sample request bodies.",
            "Implement dynamic webhook listener URLs that capture incoming HTTP requests and persist headers, body, IP, and timestamps.",
            "Build the responsive React UI featuring a collection sidebar, tabbed request editor, JSON syntax highlighting, and response viewer.",
            "Add real-time webhook payload streaming (Server-Sent Events) and request history filtering by HTTP method and status code.",
            "Write automated unit and integration tests using Vitest/Supertest covering OpenAPI parsing, variable interpolation, and webhook storage.",
            "Configure GitHub Actions CI to run type checks, linting, test suite, and Docker image build checks on every pull request.",
            "Perform performance profiling, accessibility pass (keyboard navigation, ARIA labels), and security audit of proxy/auth middleware.",
            "Write user guide, API reference docs, and Docker Compose setup instructions; publish repo and record a 5-minute demo.",
        ],
    },
    "chidi-okeke": {
        "project": "Energy Consumption & Smart Grid Load Forecasting Analytics",
        "projectDesc": "Analyze hourly utility power consumption and weather records to identify peak-demand patterns, forecast short-term load surges, and deliver a grid efficiency monitoring dashboard.",
        "tools": "SQL (SQLite / PostgreSQL), Python (pandas, matplotlib, scikit-learn), Power BI Desktop, Kaggle Energy Dataset, GitHub",
        "tasks": [
            "Acquire public hourly electricity consumption and temperature dataset, define stakeholder goals, and author a complete data dictionary.",
            "Clean time-series records in Python: fix timezone mismatches, daylight-saving duplicates, missing meter intervals, and sensor spikes.",
            "Store cleaned hourly data in SQL and write window-function queries for 24-hour rolling load, daily peak hours, and weekly anomalies.",
            "Perform exploratory data analysis comparing consumption across weekdays vs. weekends, holidays, seasons, and temperature bands.",
            "Engineer lag features (24h, 48h, 168h), moving averages, and cooling/heating degree-hour indicators for forecasting.",
            "Build baseline and tree-based short-term load forecasting models (Linear Regression, Random Forest / Gradient Boosting).",
            "Evaluate model performance using MAE, RMSE, and MAPE broken down by peak vs. off-peak hours and seasonal periods.",
            "Identify top peak-shaving windows and quantify potential cost savings from shifting flexible loads to off-peak periods.",
            "Design an interactive Power BI dashboard with load heatmaps (hour vs. day), forecast-vs-actual overlays, and weather correlation visuals.",
            "Run data quality and SQL-to-Power-BI reconciliation tests verifying aggregate kWh totals match raw utility logs.",
            "Draft a concise Grid Efficiency & Load Management Report with actionable demand-response recommendations.",
            "Organize SQL scripts, Python notebooks, dashboard exports, and README documentation; publish the final repo to GitHub.",
        ],
    },
    "prince-paneliya": {
        "project": "Public Transit Ridership & Route Reliability Analytics",
        "projectDesc": "Analyze bus/rail ridership volumes, stop-level delay records, and weather impacts to pinpoint chronic bottleneck routes and deliver an executive transit reliability dashboard.",
        "tools": "SQL, Python (pandas, matplotlib, seaborn), Power BI Desktop, Excel, Open Transit GTFS/CSV Data, GitHub",
        "tasks": [
            "Select an open municipal transit ridership and delay dataset, define KPI targets, and document all tables and route codes.",
            "Clean raw trip logs in Python: remove test runs, normalize route identifiers, parse arrival/departure timestamps, and impute missing values.",
            "Load processed records into SQL and build views for On-Time Performance (OTP), headway variance, and boardings per revenue hour.",
            "Perform exploratory data analysis comparing weekday rush-hour vs. weekend demand, seasonal ridership shifts, and weather impacts.",
            "Rank routes and corridors by delay frequency, dwell time, and passenger-delay impact to expose chronic congestion bottlenecks.",
            "Build a passenger crowding and capacity-utilization analysis identifying under-served and over-capacity trips by time window.",
            "Compute route-level reliability trends (MoM/YoY) in Excel/SQL and validate all formulas against sample trip audits.",
            "Create a multi-page Power BI Transit Performance Dashboard with route slicers, time-of-day heatmaps, and OTP KPI cards.",
            "Perform statistical comparison (before/after or peak/off-peak) to test whether weather or route length significantly drives delays.",
            "Execute data validation checks across all SQL queries and BI visuals to guarantee zero duplicate trips or unmapped route IDs.",
            "Write a 3-page Service Optimization Brief recommending timetable padding, express trips, and fleet reallocation.",
            "Package all scripts, SQL queries, dashboard files, and project documentation into a clean, reproducible GitHub repository.",
        ],
    },
    "lakshmi-prasanna-tanikonda": {
        "project": "Event-Driven Notification & Alert Dispatch Microservice",
        "projectDesc": "Design and build a fault-tolerant notification microservice that accepts event triggers, renders reusable templates, delivers messages asynchronously with retries and dead-letter queues, and tracks delivery analytics.",
        "tools": "Java 17 (Spring Boot) or Node.js (TypeScript), PostgreSQL, Redis / RabbitMQ, Docker, Postman, JUnit / Jest, GitHub",
        "tasks": [
            "Define architecture diagram, event schemas, delivery SLAs, and OpenAPI specification for email/webhook/in-app notifications.",
            "Bootstrap the project with Docker Compose (PostgreSQL + message broker/Redis), linting rules, and Flyway/Prisma migrations.",
            "Design relational schema for notification templates, user channel preferences, delivery jobs, attempts, and dead-letter records.",
            "Implement REST APIs to register templates (with variable interpolation), manage opt-in/out preferences, and enqueue notification events.",
            "Build an asynchronous worker consumer that dequeues jobs, checks user preferences, and dispatches via mock SMTP/webhook providers.",
            "Implement idempotency keys, exponential-backoff retry policies, and dead-letter queue (DLQ) routing for persistent failures.",
            "Add rate limiting per tenant/channel and structured JSON logging with correlation IDs for end-to-end event tracing.",
            "Build read-only ops APIs to query delivery status, inspect DLQ payloads, and manually replay failed notifications.",
            "Write unit and integration tests covering template rendering, idempotency, retry backoff, and DLQ handling (>80% coverage).",
            "Add health/readiness probes and Prometheus-style metrics (sent count, failure rate, queue depth, dispatch latency).",
            "Run load tests simulating burst traffic and verify graceful backpressure, database index tuning, and zero dropped events.",
            "Publish Swagger docs, Postman collection, architecture README, and Docker Compose startup guide to GitHub.",
        ],
    },
    "praveen-kumar-borra": {
        "project": "Patient Scheduling & Clinic Billing Management System (.NET Core)",
        "projectDesc": "Architect and deliver a full-stack healthcare administration app with ASP.NET Core Web API, Entity Framework Core, SQL Server, and Angular/React for appointments, provider calendars, and patient invoicing.",
        "tools": "C#, ASP.NET Core 8, Entity Framework Core, SQL Server, Angular / React (TypeScript), xUnit, Docker, GitHub",
        "tasks": [
            "Define clinic workflow requirements, user roles (Admin, Doctor, Front Desk, Patient), and ERD for appointments, providers, and invoices.",
            "Scaffold ASP.NET Core Web API using clean layered architecture (API, Application, Domain, Infrastructure) and Serilog logging.",
            "Implement EF Core Code-First entities, relationships, indexes, and SQL Server migrations with realistic seeded clinic data.",
            "Build authentication and role-based authorization using ASP.NET Identity and JWT access/refresh tokens.",
            "Develop REST endpoints for provider availability schedules, conflict-checked appointment booking, check-in, and cancellation.",
            "Create billing and invoicing APIs with line items, insurance copay calculation, payment status tracking, and PDF receipt generation.",
            "Build the Angular/React frontend with provider calendar view, appointment booking modal, patient directory, and billing table.",
            "Write optimized SQL Server stored procedures and LINQ projections for daily clinic revenue, no-show rates, and provider utilization.",
            "Implement FluentValidation rules, global ProblemDetails error handling, and response caching on lookup endpoints.",
            "Write xUnit + Moq tests covering double-booking prevention, invoice calculations, and role authorization policies.",
            "Perform UI responsiveness checks, accessibility review, and API integration testing with Postman/Swagger.",
            "Containerize API + SQL Server with Docker Compose, write comprehensive README and API docs, and push solution to GitHub.",
        ],
    },
    "harshitha-kakumanu": {
        "project": "Accessible Design System & Interactive Component Storybook",
        "projectDesc": "Create a modular, WCAG 2.1 AA-compliant UI component library with semantic design tokens, dark/light/high-contrast themes, keyboard navigation, automated visual tests, and interactive documentation.",
        "tools": "HTML5, Modern CSS3 (Custom Properties), TypeScript / JavaScript, React or Web Components, Storybook, Vite, GitHub Pages",
        "tasks": [
            "Audit modern design systems, define brand/semantic design tokens (color, spacing, typography, elevation, motion), and structure repository.",
            "Set up Vite + Storybook workspace with CSS custom properties, automated token export, and light/dark/high-contrast theme switching.",
            "Build foundational layout and input primitives: Button, IconButton, Input, Select, Checkbox, Radio, and Switch with all states.",
            "Develop feedback and overlay components: Alert, Toast notification stack, Modal dialog (focus-trapped), Tooltip, and Popover.",
            "Build navigation and data display components: Tabs, Accordion, Breadcrumbs, Pagination, Badge, Card, and responsive DataTable.",
            "Implement full keyboard interaction specs (arrow-key roving tabindex, Escape dismissal, focus restoration) and ARIA attributes.",
            "Write interactive Storybook stories with live prop controls, usage guidelines, do/don't examples, and responsive viewport previews.",
            "Add unit and accessibility tests (Vitest + Testing Library + axe-core) verifying zero critical WCAG violations per component.",
            "Optimize CSS bundle size, tree-shaking, and font loading; verify Lighthouse Performance and Accessibility scores >95.",
            "Build a showcase documentation site featuring a live Theme Builder that copies generated CSS variable overrides.",
            "Run cross-browser verification (Chrome, Firefox, Edge, Safari) and mobile touch-target audits (44x44px minimum).",
            "Deploy live Storybook/docs site to GitHub Pages, publish component changelog and README, and record a 5-minute walkthrough.",
        ],
    },
    "karthik-kalyan-kakumanu": {
        "project": "Distributed Feature Flag & Gradual Rollout Management Platform",
        "projectDesc": "Build a backend platform and lightweight SDK that lets teams toggle features dynamically, target user segments via percentage rollouts, audit every configuration change, and evaluate flags in milliseconds.",
        "tools": "Python (FastAPI) or Node.js (TypeScript), PostgreSQL, Redis, Docker, PyTest / Jest, GitHub Actions",
        "tasks": [
            "Define feature flag domain concepts (boolean/multivariate flags, environments, targeting rules, percentage rollouts) and OpenAPI contract.",
            "Scaffold project with Docker Compose (PostgreSQL + Redis), strict linting, formatting, and database migration tooling.",
            "Design relational schema for projects, environments, flags, targeting rules, API keys, and immutable audit logs.",
            "Build CRUD management APIs for flags and environments with optimistic locking and change-reason validation.",
            "Implement deterministic rule-evaluation engine supporting attribute targeting (email domain, country, tier) and hashed percentage rollouts.",
            "Add Redis read-through caching and pub/sub invalidation to serve flag evaluation requests with sub-10ms latency.",
            "Build a lightweight client SDK (Python/JS) with local in-memory caching, fallback defaults, and background polling.",
            "Implement API key scoping (admin vs. read-only SDK keys), RBAC roles, and complete before/after audit diff history.",
            "Write unit and integration tests covering rule precedence, consistent bucketing, cache invalidation, and invalid payloads.",
            "Create a simple web admin console to toggle flags, adjust rollout sliders, preview rule evaluations, and browse audit logs.",
            "Run load tests benchmarking evaluation throughput, add rate limiting, and audit security controls (key hashing, input sanitization).",
            "Set up GitHub Actions CI, write SDK integration guide and architecture docs, and publish final repository to GitHub.",
        ],
    },
    "shrey-sandeep-jain": {
        "project": "Airline Flight Delay & Route Punctuality Analytics",
        "projectDesc": "Analyze commercial flight departure/arrival logs, carrier performance, and airport congestion data to pinpoint delay causes, quantify seasonal patterns, and deliver an interactive aviation punctuality dashboard.",
        "tools": "SQL (SQLite / PostgreSQL), Python (pandas, matplotlib, seaborn), Power BI Desktop, Excel, Kaggle Flight Delay Dataset, GitHub",
        "tasks": [
            "Download a public commercial flight delay dataset, define analysis scope, and create a data dictionary for carrier/airport/delay codes.",
            "Clean raw flight logs in Python: separate cancelled/diverted flights, standardize timestamps, fix negative airtime anomalies, and handle nulls.",
            "Import cleaned records into SQL and write queries measuring on-time arrival rate (<=15 min), cancellation rate, and average delay by carrier.",
            "Perform EDA breaking delays down by cause (carrier, weather, NAS, security, late aircraft) across months, days, and departure hours.",
            "Analyze airport hub congestion by comparing departure vs. arrival delays, turnaround pressure, and taxi-out times.",
            "Build route-level reliability rankings (best and worst 20 city pairs) and flag chronic cascading-delay flight numbers.",
            "Calculate seasonal delay severity trends and average buffer-time accuracy in Excel/SQL with pivot validation checks.",
            "Design a 3-page Power BI Aviation Punctuality Dashboard with carrier/airport slicers, cause breakdown charts, and route matrix.",
            "Perform statistical correlation analysis testing distance, schedule hour, and day-of-week effects on severe (>60 min) delays.",
            "Execute automated reconciliation checks verifying dashboard metrics match SQL aggregations with zero rounding discrepancies.",
            "Write a 3-page Executive Aviation Insights Report highlighting top bottleneck airports and schedule-buffering recommendations.",
            "Package notebooks, SQL queries, Power BI report, README, and presentation deck; push everything to GitHub.",
        ],
    },
    "gregory-geevarghese": {
        "project": "Personal Expense Splitter & Group Settlement Web App",
        "projectDesc": "Design and develop a responsive full-stack app that lets roommates and travel groups log shared expenses, split costs unevenly, compute minimum settlement transfers, and export monthly balance summaries.",
        "tools": "React (TypeScript), Node.js / Express, PostgreSQL / SQLite, Jest / Vitest, Docker, GitHub",
        "tasks": [
            "Gather user scenarios, define functional specs, wireframes, and ERD for users, groups, memberships, expenses, splits, and settlements.",
            "Initialize full-stack repository with TypeScript, ESLint, database migrations, environment config, and health check endpoint.",
            "Implement JWT authentication, password hashing, and group invitation links with membership validation.",
            "Build backend APIs for creating groups, logging expenses (equal, exact amount, and percentage splits), and enforcing sum invariants.",
            "Implement the debt-simplification algorithm (min-cash-flow graph reduction) to minimize the number of settlement transfers per group.",
            "Add settlement recording, balance recalculation, edit/delete audit trail, and category spending summaries.",
            "Develop a responsive React frontend with group dashboards, multi-mode expense entry form, live balance badges, and settlement view.",
            "Add filtering by member, category, and date range plus CSV/PDF monthly group statement export.",
            "Write unit and integration tests targeting rounding edge cases (penny splits), debt simplification, and auth permissions.",
            "Add client/server form validation, accessible error messaging, and optimistic UI feedback with rollback on failure.",
            "Containerize app with Docker Compose, perform cross-browser/mobile layout checks, and tune slow balance queries.",
            "Write README with algorithm walkthrough, API documentation, screenshots, and live demo video; publish repository to GitHub.",
        ],
    },
    "ramya-chinta": {
        "project": "Digital Document Vault & Expiring-File Sharing Platform",
        "projectDesc": "Build a secure web application for uploading, organizing, tagging, and sharing documents via password-protected, expiring links with download limits, checksum verification, and activity audit logs.",
        "tools": "Node.js / Express (or Python FastAPI), React, PostgreSQL / SQLite, Local/S3 Object Storage (MinIO), Docker, GitHub",
        "tasks": [
            "Define threat model, functional requirements, and schema for users, folders, files, versions, share links, and access logs.",
            "Scaffold backend + frontend workspace with Docker Compose (database + MinIO S3-compatible storage) and linting setup.",
            "Implement authentication, encrypted session/JWT handling, and strict per-user folder/file ownership authorization.",
            "Build streaming multipart file upload and download endpoints with MIME-type validation, size limits, and SHA-256 checksums.",
            "Add folder hierarchy, tagging, full-text filename/tag search, and soft-delete trash bin with restore capability.",
            "Implement expiring share links supporting optional expiration timestamps, max-download caps, and bcrypt-protected link passcodes.",
            "Build file versioning so re-uploading a document preserves previous revisions with instant rollback support.",
            "Develop the React vault UI with drag-and-drop uploads, progress indicators, folder breadcrumbs, and share-link modal.",
            "Record immutable access logs (upload, preview, download, link revoked) and display a per-file activity timeline.",
            "Write automated tests covering path-traversal prevention, expired/revoked links, quota limits, and version restores.",
            "Perform OWASP security checklist review (signed URLs, secure headers, CORS, rate limiting) and performance check on large files.",
            "Finalize architecture docs, API spec, deployment guide, and 5-minute demo video; publish complete repo to GitHub.",
        ],
    },
    "siddardha-sai-muppala": {
        "project": "Online Auction & Real-Time Bidding Backend (Java Spring Boot)",
        "projectDesc": "Develop a concurrency-safe Java Spring Boot auction service supporting item listings, timed bidding windows, optimistic/pessimistic lock handling for simultaneous bids, automatic winner selection, and WebSocket live updates.",
        "tools": "Java 17, Spring Boot 3, Spring Data JPA, PostgreSQL, WebSocket (STOMP), JUnit 5, Testcontainers, Docker, GitHub",
        "tasks": [
            "Define auction lifecycle states (DRAFT, ACTIVE, CLOSED, CANCELLED), bidding rules, anti-sniping extension logic, and OpenAPI spec.",
            "Scaffold Maven Spring Boot 3 project with layered architecture, PostgreSQL via Docker Compose, and Flyway migrations.",
            "Design JPA entities (User, Listing, Bid, AutoBidProxy, AuctionResult) with constraints and composite indexes on listing/time.",
            "Implement Spring Security with JWT authentication and role checks preventing sellers from bidding on their own listings.",
            "Build listing management REST APIs with pagination, category/price filters, and scheduled start/end transitions.",
            "Implement core bidding engine using pessimistic/optimistic locking inside ACID transactions to prevent race-condition overwrites.",
            "Add WebSocket (STOMP) broadcasting so subscribers receive live highest-bid updates, bid count, and countdown extensions.",
            "Build proxy auto-bidding logic that automatically increments bids up to a bidder's concealed maximum ceiling.",
            "Implement scheduled auction-closing job that finalizes winning bids, marks losers, and emits winner settlement records.",
            "Write JUnit 5 + Mockito tests and concurrent multi-threaded integration tests proving zero lost or invalid winning bids.",
            "Add actuator metrics, global exception handling, query profiling (EXPLAIN ANALYZE), and Swagger UI documentation.",
            "Containerize with multi-stage Dockerfile, document Postman/WebSocket demo flow, write README, and push to GitHub.",
        ],
    },
    "venkata-sai-varun": {
        "project": "Multi-Source E-Commerce Lakehouse ETL & Data Quality Platform",
        "projectDesc": "Engineer a reproducible medallion-architecture (Bronze/Silver/Gold) ETL pipeline ingesting CSV, JSON, and API order streams into a dimensional warehouse with automated schema contracts, SCD Type 2 tracking, and Airflow orchestration.",
        "tools": "Python (PySpark / pandas), PostgreSQL / DuckDB, Apache Airflow, dbt Core, MinIO (S3 simulation), Docker, GitHub",
        "tasks": [
            "Define medallion architecture diagram (Bronze → Silver → Gold), SLAs, data contracts, and source schemas (orders, customers, products, returns).",
            "Stand up local containerized stack with Docker Compose: MinIO object storage, PostgreSQL warehouse, and Airflow scheduler/webserver.",
            "Build Bronze ingestion scripts pulling batch CSV drops, nested JSON clickstream logs, and paginated mock REST API responses.",
            "Implement idempotent PySpark/Python Bronze→Silver jobs handling deduplication, timestamp normalization, currency conversion, and schema drift.",
            "Implement Slowly Changing Dimension (SCD Type 2) logic for customer address/tier history and product pricing updates.",
            "Build Gold dimensional mart models using dbt Core (`fct_orders`, `fct_returns`, `dim_customer`, `dim_product`, `dim_date`).",
            "Author automated data quality tests (Great Expectations + dbt tests) validating freshness, uniqueness, referential integrity, and totals.",
            "Orchestrate end-to-end daily DAGs in Apache Airflow with task retries, SLA miss hooks, and quarantine routing for bad records.",
            "Optimize Gold-layer partitioning, clustering/indexing, and incremental materializations; benchmark full vs. incremental run times.",
            "Build an operational pipeline monitoring summary table tracking row counts, run duration, rejected record %, and freshness lag.",
            "Write end-to-end integration tests verifying reconciliation from raw Bronze files to final Gold revenue aggregates.",
            "Create data lineage diagram, operational runbook, and README setup guide; push all DAGs, dbt models, and Docker files to GitHub.",
        ],
    },
    "sree-harsha-tumuluri": {
        "project": "AI Code Review & Pull Request Risk Summarizer",
        "projectDesc": "Build an automated AI developer tool that analyzes Git diffs, flags potential security/logic/style issues, generates concise PR summaries and test suggestions, and exposes both a CLI and FastAPI webhook service.",
        "tools": "Python, FastAPI, GitPython, AST / Tree-sitter, LLM API / Local Ollama, PyTest, Docker, GitHub Actions",
        "tasks": [
            "Define review taxonomy (security, bug risk, performance, readability, missing tests) and assemble 20 sample buggy/clean Git diffs.",
            "Build a Git diff parser and hunk chunker preserving file paths, line numbers, language detection, and surrounding context lines.",
            "Integrate static pre-checks (regex secret scanning, Bandit/Ruff hooks) to supply deterministic findings alongside AI context.",
            "Design structured JSON-output prompting templates producing severity-ranked comments, rationale, and suggested code patches.",
            "Implement response validator and deduplication filter to discard hallucinated line numbers and low-confidence noise.",
            "Build a PR summary generator that distills multi-file diffs into key changes, blast radius, and suggested reviewer test checklist.",
            "Develop a FastAPI service with a GitHub-style webhook endpoint and synchronous `/review` REST API for local diff uploads.",
            "Create a CLI command (`pr-review`) that inspects staged local git changes and prints color-coded terminal feedback.",
            "Evaluate precision, usefulness, and noise rate against the 20-diff benchmark; refine prompts and chunk thresholds.",
            "Add token-budget enforcement, caching by diff hash, rate-limit retries, and pytest unit tests with mocked LLM responses.",
            "Integrate the CLI as a sample GitHub Actions workflow posting review reports as workflow artifacts / PR summaries.",
            "Document architecture, prompt versioning, safety guidelines, and demo recording; publish complete repository to GitHub.",
        ],
    },
    "reecha-meghana": {
        "project": "Insurance Claims Automation & Fraud Triage Transformation (BRD + BI)",
        "projectDesc": "Bridge business analysis and analytics for a property/auto insurance claims workflow: map AS-IS/TO-BE processes, analyze claims-cycle data, author a full BRD and UAT matrix, and build an executive claims triage dashboard.",
        "tools": "draw.io, Excel (Power Query), SQL, Power BI Desktop, Jira / Confluence (free), Google Docs & Slides, GitHub",
        "tasks": [
            "Draft a formal Project Charter defining scope, objectives (reduce claim cycle time and manual triage), stakeholders, and success metrics.",
            "Acquire a public insurance claims dataset, build a data dictionary, and profile claim amounts, turnaround days, and denial/fraud indicators.",
            "Map the current AS-IS claims intake, adjuster assignment, investigation, and payout workflow in draw.io swimlanes, calling out bottlenecks.",
            "Perform SQL/Excel bottleneck analysis identifying claim categories, regions, and document gaps driving longest cycle times.",
            "Design the TO-BE automated straight-through processing (STP) and risk-based fraud triage workflow in draw.io with efficiency estimates.",
            "Author 15 Agile user stories with Given/When/Then Gherkin acceptance criteria organized across Intake, Triage, Approval, and Reporting.",
            "Build a structured Requirements Traceability Matrix (RTM) and Gap Analysis sheet in Excel/Sheets with MoSCoW prioritization.",
            "Design an interactive Power BI Claims Operations Dashboard tracking Cycle Time, Loss Ratio, STP %, Aging Backlog, and Fraud Flags.",
            "Draft Non-Functional Requirements covering PII/compliance, audit logging, SLA latency, role-based access, and availability.",
            "Create a 15-case UAT Test Plan covering happy-path fast-track claims, flagged high-value claims, missing docs, and duplicate-claim rules.",
            "Consolidate Charter, EDA insights, process maps, BRD/FRD, NFRs, and UAT summary into a complete Business Requirements Document.",
            "Build a 10-slide executive presentation deck pairing analytical charts with process ROI recommendations; publish all artifacts to GitHub.",
        ],
    },

    # ══════════════════════════════════════════════════════════════════════════
    # BRIDGEPOINT CAREERS LLC (21 candidates)
    # ══════════════════════════════════════════════════════════════════════════
    "alma-babydasan": {
        "project": "Multi-Tenant Equipment Rental & Maintenance Tracker",
        "projectDesc": "Build a full-stack web application enabling organizations to manage tool/asset inventory, schedule rentals, detect booking overlaps, log preventive maintenance windows, and view utilization reports.",
        "tools": "TypeScript, Node.js / Express, React, PostgreSQL / SQLite, Jest, Docker, GitHub",
        "tasks": [
            "Define functional specs, user roles (Org Admin, Dispatcher, Staff), rental state machine, and relational ERD.",
            "Scaffold backend and frontend workspace with TypeScript, ESLint, migrations, and seeded sample equipment catalogs.",
            "Implement multi-tenant JWT authentication and strict tenant-isolation middleware on every database query.",
            "Build REST APIs for asset CRUD, category tagging, QR/serial tracking, condition notes, and availability status.",
            "Implement reservation booking logic with date-range overlap prevention and automated return-overdue detection.",
            "Add maintenance log and scheduled downtime endpoints that automatically block assets from rental during servicing.",
            "Build a responsive React dashboard featuring asset catalog cards, booking calendar timeline, and check-out/check-in flows.",
            "Add utilization reporting APIs (days rented, idle %, maintenance cost per asset) with CSV export support.",
            "Write unit and integration tests covering tenant isolation, concurrent overlap checks, and status transitions.",
            "Implement structured error responses, request validation, audit history trail, and pagination/filtering.",
            "Containerize with Docker Compose, perform responsive/accessibility QA, and optimize availability query indexes.",
            "Publish OpenAPI spec, user guide, architecture README, and 5-minute demo walkthrough to GitHub.",
        ],
    },
    "yash-sodvadiya": {
        "project": "GitOps Kubernetes Platform & Observability Stack (Kind + Terraform + ArgoCD)",
        "projectDesc": "Provision a local production-like Kubernetes platform using Terraform, Kind/k3d, Helm, and ArgoCD with automated GitOps deployments, Prometheus/Grafana observability, network policies, and chaos/DR verification.",
        "tools": "Docker, Kind / k3d, Terraform, Helm, ArgoCD, Prometheus, Grafana, Loki, Trivy, GitHub Actions",
        "tasks": [
            "Design platform architecture diagram (cluster topology, namespaces, ingress, GitOps repo layout, observability pipeline) and security baseline.",
            "Write Terraform/scripts to provision a multi-node local Kind/k3d Kubernetes cluster with ingress-nginx and isolated namespaces.",
            "Package a sample multi-tier microservice app (API + worker + DB) as a configurable Helm chart with probes and resource limits.",
            "Bootstrap ArgoCD and configure GitOps Application manifests syncing dev and staging environments automatically from Git.",
            "Implement Kubernetes RBAC roles, ServiceAccounts, and zero-trust NetworkPolicies restricting cross-namespace traffic.",
            "Deploy External Secrets / sealed-secrets pattern to eliminate plaintext credentials from manifests and automate config reloads.",
            "Install kube-prometheus-stack (Prometheus + Alertmanager + Grafana) and Loki for centralized metrics and log aggregation.",
            "Build custom Grafana dashboards tracking CPU/memory saturation, HTTP 5xx error rates, p95 latency, and pod restarts.",
            "Configure alerting rules (CrashLoopBackOff, high error rate, disk pressure) wired to a mock webhook alert receiver.",
            "Integrate GitHub Actions CI running kubeconform, Helm lint, Trivy image scans, and tfsec/Checkov policy checks.",
            "Run failover and backup/restore drills (pod eviction, rolling rollback, simulated database snapshot restore) and record RTO/RPO.",
            "Write complete Platform Runbook, DR playbook, architecture docs, and README; publish all Terraform/Helm/GitOps code to GitHub.",
        ],
    },
    "akhila-jangam": {
        "project": "Real Estate Housing Market & Price-per-SqFt Analytics",
        "projectDesc": "Analyze residential property listings, neighborhood amenities, historical price movements, and days-on-market to deliver an interactive housing affordability and investor valuation dashboard.",
        "tools": "SQL, Python (pandas, matplotlib, seaborn), Power BI Desktop, Excel (Power Query), Kaggle Housing Dataset, GitHub",
        "tasks": [
            "Source a public real estate listing/sales dataset, define buyer vs. investor questions, and write a comprehensive data dictionary.",
            "Clean raw property records in Power Query/Python: fix unit inconsistencies, outliers in lot/sqft, missing beds/baths, and duplicate listings.",
            "Perform EDA analyzing median price, price per sq.ft., and days-on-market by neighborhood, property type, and year built.",
            "Write SQL queries computing rolling quarterly appreciation rates, price-to-rent ratios, and inventory turnover by zip code.",
            "Build a neighborhood comparison scorecard ranking areas by affordability, appreciation growth, and liquidity (fast sales).",
            "Analyze renovation/amenity premiums (garage, pool, extra bedroom, school rating proxies) using grouped comparisons and correlation plots.",
            "Build an Excel mortgage & rental-yield calculator integrated with cleaned neighborhood price averages.",
            "Create a 3-page Power BI Real Estate Market Dashboard with zip-code map visuals, trend lines, and interactive price slicers.",
            "Validate data quality across zip codes and reconcile Power BI KPI cards directly against SQL summary queries.",
            "Draft a Market Trends & Affordability Brief spotlighting undervalued zip codes and seasonal buyer leverage windows.",
            "Design an executive slide deck with visual callouts tailored for first-time buyers and residential investors.",
            "Organize cleaned datasets, SQL files, Excel models, Power BI template, and README in a GitHub repository.",
        ],
    },
    "anvitha-gaddam": {
        "project": "SaaS Product Adoption & Onboarding Funnel Analytics",
        "projectDesc": "Analyze user sign-up events, activation milestones, feature usage logs, and retention cohorts to identify onboarding drop-offs and deliver a self-serve Product Analytics dashboard.",
        "tools": "SQL (window functions / CTEs), Python (pandas, matplotlib), Power BI Desktop, Excel, GitHub",
        "tasks": [
            "Define SaaS product telemetry schema (users, signups, feature_events, plans), North Star metric, and activation event definitions.",
            "Generate/download a realistic SaaS product event dataset and verify timestamp ordering, bot filtering, and schema completeness.",
            "Clean event logs in Python: deduplicate retried events, standardize event names, and map anonymous IDs to signed-up user accounts.",
            "Write SQL CTEs to build the step-by-step onboarding funnel (Signup → Email Verified → First Project → Invited Teammate → Active).",
            "Perform cohort retention analysis (Day 1, Day 7, Day 30, Week 1–12) segmented by acquisition channel and pricing tier.",
            "Identify 'Aha Moment' behaviors by comparing 30-day retention of users who complete key actions vs. those who do not.",
            "Compute stickiness metrics (DAU/MAU, WAU/MAU), feature adoption curves, and time-to-first-value distributions.",
            "Build an interactive Power BI Product Health Dashboard with funnel drop-off visuals, cohort heatmap, and segment filters.",
            "Analyze power users vs. dormant accounts to propose targeted in-app nudges and onboarding checklist improvements.",
            "Run QA reconciliation verifying funnel counts, cohort denominators, and retention % match SQL query outputs exactly.",
            "Write a 3-page Product Growth Insights Memo prioritizing top 4 onboarding experiments by estimated activation lift.",
            "Publish SQL library, Python analysis notebooks, dashboard files, and project README to GitHub.",
        ],
    },
    "anil-budhathoki": {
        "project": "Food Delivery Operations & Courier SLA Analytics",
        "projectDesc": "Analyze restaurant prep times, courier travel distances, traffic/weather conditions, and late-delivery incidents to build a last-mile delivery SLA scorecard and optimization report.",
        "tools": "SQL, Python (pandas, seaborn, scikit-learn), Power BI Desktop, Excel, Kaggle Food Delivery Dataset, GitHub",
        "tasks": [
            "Acquire a public food delivery operations dataset, define SLA thresholds (e.g., 35-min promise), and document all columns.",
            "Clean delivery records in Python: fix malformed coordinates, missing ratings, negative prep durations, and string-typed numeric fields.",
            "Compute haversine delivery distances and decompose total order time into Prep Time, Pickup Wait, and Transit Time.",
            "Write SQL aggregations comparing SLA breach %, average delivery duration, and rating drops by city, cuisine, and weather.",
            "Perform EDA examining peak lunch/dinner rush congestion, vehicle type efficiency, and multi-order batching delays.",
            "Build a delivery-time estimation model (Random Forest / Gradient Boosting) and evaluate MAE/RMSE across traffic tiers.",
            "Rank restaurants and courier zones by chronic prep/dispatch delay variance using control-chart style summaries.",
            "Design an interactive Power BI Last-Mile Ops Dashboard with SLA compliance gauges, city heatmaps, and delay decomposition bars.",
            "Test statistical significance of rating drops when deliveries exceed promised ETA by 5, 10, and 15+ minutes.",
            "Audit data transformations and reconcile BI KPI totals with independent SQL and Excel pivot validations.",
            "Author an Operations Improvement Report quantifying ETA-buffer adjustments and courier-staging recommendations.",
            "Package notebooks, SQL queries, dashboard exports, and documentation; push complete project to GitHub.",
        ],
    },
    "hrishikesh-hete": {
        "project": "Hotel Booking Cancellation & Revenue Yield Analytics",
        "projectDesc": "Examine resort and city hotel reservation histories, lead times, booking channels, and seasonality to quantify cancellation losses, forecast net occupancy, and deliver a revenue management dashboard.",
        "tools": "SQL, Python (pandas, matplotlib, seaborn), Power BI Desktop, Excel, Kaggle Hotel Booking Dataset, GitHub",
        "tasks": [
            "Download the Hotel Booking Demand dataset, define hospitality KPIs (ADR, RevPAR, Cancellation Rate, Lead Time), and author a data dictionary.",
            "Clean reservation data in Python: remove zero-guest ghost bookings, handle missing country/agent IDs, and construct exact arrival dates.",
            "Load clean records into SQL and analyze cancellation rates by hotel type, deposit policy, market segment, and booking channel.",
            "Perform EDA on booking lead-time distributions, length-of-stay patterns, repeat guests, and peak-season pricing (ADR).",
            "Quantify revenue-at-risk from last-minute cancellations vs. early cancellations across OTA, Direct, and Corporate channels.",
            "Build a demand & cancellation cohort matrix (Month × Lead-Time Bucket) to guide overbooking buffer strategies.",
            "Analyze pricing elasticity and special-request/room-upgrade patterns influencing guest satisfaction and cancellation odds.",
            "Create a 3-page Power BI Hospitality Revenue Dashboard covering Occupancy/ADR, Cancellation Risk, and Channel Profitability.",
            "Perform statistical comparisons verifying whether deposit type and room-type reassignment significantly alter cancellation rates.",
            "Run data integrity checks reconciling room nights, ADR averages, and total revenue across SQL, Excel, and Power BI.",
            "Write a Revenue Yield Strategy Report recommending dynamic deposit policies, OTA mix adjustments, and overbooking caps.",
            "Package notebooks, SQL scripts, dashboard files, and executive summary deck; publish repository to GitHub.",
        ],
    },
    "vivek-kathrotiya": {
        "project": "AI Copilot Self-Serve Onboarding & PLG Activation Experiment",
        "projectDesc": "Lead product strategy and growth experimentation for launching an AI assistant inside a B2B SaaS onboarding flow—covering discovery, PRD, instrumentation spec, A/B test design, and rollout playbook.",
        "tools": "Figma / FigJam, Notion / Confluence, Jira (free), Amplitude / Mixpanel mock schemas, Google Sheets, GitHub",
        "tasks": [
            "Conduct competitive tear-down of 4 B2B SaaS AI onboarding experiences and synthesize user pain points into JTBD personas.",
            "Define PLG product vision, North Star Metric (Team Activation Rate), input metrics, and quarterly OKRs for the AI Copilot.",
            "Map the current onboarding funnel and identify top friction steps suitable for guided AI assistance vs. deterministic templates.",
            "Author a comprehensive PRD covering prompt workflows, guardrails, latency budgets, edge cases, and non-goals.",
            "Design interactive onboarding wireframes and empty-state copilot flows in Figma (happy path, fallback, dismiss, feedback).",
            "Build an event-tracking instrumentation plan (tracking plan table: Event Name, Properties, Trigger, Owner) for funnel analytics.",
            "Prioritize 10 growth experiment hypotheses (activation, invite loop, upgrade trigger) using ICE/RICE scoring in Jira/Notion.",
            "Design a rigorous A/B experiment spec: primary/secondary/guardrail metrics, MDE, sample-size calculation, and ramp schedule.",
            "Analyze a simulated experiment dataset (retention lift, hallucination reports, support tickets, p-value/confidence intervals).",
            "Perform usability review synthesis with 5 scenario-based walkthroughs and log prioritized UX/copy iterations.",
            "Create a GTM launch brief covering phased rollout criteria, pricing/quota packaging, release notes, and enablement FAQ.",
            "Compile executive readout deck and portfolio case study linking all Figma, PRD, tracking, and experiment artifacts on GitHub.",
        ],
    },
    "supreet-kaur": {
        "project": "Supply Chain Carbon Footprint & Logistics Sustainability Analytics",
        "projectDesc": "Analyze freight shipment distances, transport modes, load weights, and carrier emissions factors to calculate CO2e footprints, benchmark greener routes, and build a sustainability KPI dashboard.",
        "tools": "SQL, Python (pandas, matplotlib, seaborn), Power BI Desktop, Excel, Public Freight/EPA Emission Factors, GitHub",
        "tasks": [
            "Define sustainability scope (Scope 3 freight CO2e), gather public shipment logs and standard EPA/DEFRA emission factors by mode.",
            "Clean shipping records in Python: standardize weight units (kg/tonnes), transport mode labels, origins/destinations, and load factors.",
            "Compute ton-kilometers and estimated CO2e emissions per shipment across Air, Ocean, Rail, and Road freight modes.",
            "Load cleaned emissions ledger into SQL and aggregate total CO2e, emissions intensity (g CO2e/ton-km), and cost per tonne by lane.",
            "Perform EDA pinpointing the top 20% highest-emitting trade lanes, expedited air-freight spikes, and under-filled truckloads.",
            "Build a 'what-if' modal-shift scenario model in Excel/Python estimating CO2e and cost impact of shifting Air→Ocean or Road→Rail.",
            "Score carriers on emission efficiency, consolidation rate, and on-time performance to identify sustainability trade-offs.",
            "Design an interactive Power BI Sustainability Dashboard with CO2e trend lines, lane emission map, and mode-shift savings cards.",
            "Perform sensitivity analysis testing how fuel/emission factor assumptions and utilization rates affect reduction targets.",
            "Execute reconciliation tests validating emission formulas and totals across raw weights, SQL tables, and Power BI visuals.",
            "Write a 3-page Net-Zero Freight Reduction Report proposing phased quarterly targets and supplier reporting standards.",
            "Package Python models, SQL scripts, Excel scenario sheet, Power BI report, and README; publish repo to GitHub.",
        ],
    },
    "sai-manohar-palevar": {
        "project": "Inventory Forecasting & Warehouse Replenishment Platform (Spring Boot + React)",
        "projectDesc": "Architect a full-stack warehouse platform using Java Spring Boot, PostgreSQL, and React that tracks multi-location stock movements, calculates reorder alerts, generates purchase orders, and exposes analytics dashboards.",
        "tools": "Java 17, Spring Boot 3, Spring Security, PostgreSQL, React (TypeScript), Docker, JUnit 5, GitHub",
        "tasks": [
            "Define warehouse domain requirements, stock ledger invariants (append-only movements), OpenAPI spec, and relational ERD.",
            "Scaffold Spring Boot 3 + Maven backend and React TypeScript frontend with Docker Compose (PostgreSQL) and Flyway migrations.",
            "Design entities for Warehouse, SKU, StockMovement, Supplier, PurchaseOrder, and ReorderRule with proper constraints/indexes.",
            "Implement Spring Security with JWT authentication and RBAC roles (Admin, Warehouse Manager, Procurement Buyer, Viewer).",
            "Build REST APIs for SKU management, atomic stock receipts/transfers/adjustments, and paginated movement ledger history.",
            "Implement automated reorder-point calculation job using rolling 30-day demand velocity, supplier lead time, and safety stock.",
            "Build Purchase Order workflow endpoints (DRAFT → APPROVED → SENT → RECEIVED) that auto-post stock receipts on delivery.",
            "Develop React UI with multi-warehouse stock overview, low-stock alert center, transfer modal, and PO approval board.",
            "Write JUnit 5 + Mockito and integration tests covering concurrent stock decrements, ledger balance accuracy, and PO workflows.",
            "Add Actuator health/metrics, Redis caching for dashboard summary queries, global error handling, and Swagger UI docs.",
            "Conduct end-to-end UAT across transfer/receiving scenarios, tune SQL indexes, and verify mobile responsiveness.",
            "Containerize full stack with Docker Compose, write architecture README and API guide, and push completed repo to GitHub.",
        ],
    },
    "adarsh-mohanty": {
        "project": "Hospital Electronic Health Record (EHR) Portal Upgrade (BRD + HL7/FHIR)",
        "projectDesc": "Lead business systems analysis for modernizing a clinic EHR patient portal—covering stakeholder discovery, HIPAA/compliance NFRs, FHIR API mapping specs, AS-IS/TO-BE flows, full BRD, and UAT execution suite.",
        "tools": "draw.io, Jira / Confluence (free), Google Docs & Sheets, Postman, Google Slides, GitHub",
        "tasks": [
            "Draft EHR Portal Modernization Charter outlining objectives (online scheduling, lab release, secure messaging), scope, KPIs, and governance.",
            "Conduct simulated stakeholder analysis (Physicians, Nurses, Billing, IT Security, Patients) with interview guides and power/interest grid.",
            "Map AS-IS clinic scheduling, lab-result notification, and refill request workflows in draw.io highlighting phone/paper delays.",
            "Design TO-BE digital patient portal flows showing self-service check-in, automated lab alerts, and clinician triage queues.",
            "Author 16 user stories across Appointment, Lab Results, Prescriptions, and Messaging modules with Gherkin acceptance criteria.",
            "Create a high-level HL7 FHIR resource mapping sheet (Patient, Appointment, Observation, MedicationRequest) for EHR integration.",
            "Document Non-Functional Requirements focused on HIPAA privacy, RBAC, encryption, audit logging, accessibility (WCAG), and 99.9% uptime.",
            "Build a Gap Analysis Matrix comparing legacy portal features vs. target state, assigning priority, effort, and mitigation actions.",
            "Draft 5 end-to-end Use Cases (main, alternate, and exception flows) covering edge cases like proxy caregiver access and urgent lab flags.",
            "Design an 18-case UAT Test Matrix and validate sample FHIR JSON payloads using Postman mock requests and schema assertions.",
            "Consolidate all specs, diagrams, traceability matrix, and cutover/training checklist into a versioned BRD/FRD document.",
            "Build a 10-slide Executive Readiness Deck with rollout roadmap and risk register; publish all deliverables to GitHub.",
        ],
    },
    "sylvester-rodrigues": {
        "project": "Procurement Spend Cube & Contract Compliance Audit",
        "projectDesc": "Analyze corporate purchase orders, vendor contracts, and invoice records to eliminate maverick spend, spot duplicate payments, quantify volume-discount savings, and deliver a formal procurement BRD and KPI dashboard.",
        "tools": "Excel (Power Query / Pivot), Power BI Desktop, Python (pandas), draw.io, Google Docs & Slides, GitHub",
        "tasks": [
            "Define audit scope, download/create a multi-category procurement PO & invoice dataset, and document data schema and compliance rules.",
            "Clean and normalize vendor master names (fuzzy duplicate checks), currency fields, cost centers, and contract expiration dates.",
            "Perform spend-cube EDA slicing total spend by category, business unit, vendor tier, and payment terms.",
            "Identify maverick (off-contract) spend, split-PO threshold evasion patterns, and duplicate invoice payment anomalies.",
            "Calculate contract compliance %, early-payment discount capture rate, and tail-spend fragmentation across top/bottom vendors.",
            "Build a savings opportunity model quantifying projected savings from vendor consolidation and negotiated volume rebates.",
            "Build an interactive Power BI Procurement Compliance Dashboard with spend cube drill-downs and anomaly flags.",
            "Map the AS-IS vs. TO-BE procure-to-pay (P2P) approval workflow in draw.io highlighting automated policy checks.",
            "Write a formal Business Requirements Document (BRD) specifying automated PO controls, contract alerts, and approval routing.",
            "Validate every KPI figure, duplicate flag, and savings projection against source transaction samples.",
            "Prepare an executive analytical report and 10-slide stakeholder presentation with prioritized quick-win recommendations.",
            "Package workbook, dashboard, BRD, diagrams, and scripts into a clean GitHub repository with a walkthrough video.",
        ],
    },
    "nevil-jack-denis": {
        "project": "B2B SaaS Usage-Based Pricing & Packaging Redesign",
        "projectDesc": "Drive end-to-end product management for transitioning a flat-rate SaaS product to hybrid usage-based pricing—covering market research, willingness-to-pay modeling, PRD, billing UX, migration plan, and launch deck.",
        "tools": "Figma, Google Sheets (Pricing Model), Notion / Jira, Google Slides, GitHub",
        "tasks": [
            "Benchmark 6 SaaS competitors' pricing tiers, value metrics, overage rules, and enterprise packaging in a comparative matrix.",
            "Interview/simulate 4 customer segments (Startup, SMB, Mid-Market, Enterprise) to uncover value perception and budget constraints.",
            "Select primary value metric (seats + API events / compute credits) and design 3 target pricing tiers plus enterprise custom rules.",
            "Build a dynamic revenue & cohort-impact simulation model in Sheets estimating ARPA, NRR, churn risk, and expansion upside.",
            "Author a detailed Pricing & Metering PRD covering quota enforcement, grace periods, mid-cycle upgrades, and proration logic.",
            "Design pricing page, usage-metering dashboard, quota-warning banner, and upgrade-checkout wireframes in Figma.",
            "Define billing telemetry events, data-accuracy SLAs, and reconciliation requirements with engineering and finance stakeholders.",
            "Draft a grandfathering & existing-customer migration strategy minimizing renewal churn and support escalations.",
            "Design phased rollout experiments (new signups first, beta cohort, A/B pricing page tests) with explicit success/guardrail KPIs.",
            "Run mock stakeholder review (Sales, Finance, CS, Legal) documenting objections, FAQ updates, and discount approval rules.",
            "Write GTM Launch Playbook: sales battlecards, calculator sheet, customer email sequence, and public changelog announcement.",
            "Build a 12-slide Board/Executive Recommendation Deck and organize all models, PRDs, and Figma exports on GitHub.",
        ],
    },
    "anjali-majan": {
        "project": "Personal Finance & Budgeting Web App UX Redesign (Design System + Prototype)",
        "projectDesc": "Research, architect, and prototype a calm, accessible personal budgeting and shared-goals app—delivering research synthesis, IA, responsive desktop/mobile Figma components, interactive prototype, and dev handoff specs.",
        "tools": "Figma, FigJam / Miro, Maze / Google Forms (usability), Contrast Checker, Google Slides, GitHub",
        "tasks": [
            "Conduct competitive UX audit of 3 budgeting apps (e.g., Monarch, YNAB, Copilot) evaluating onboarding, categorization, and visual stress.",
            "Create 2 grounded personas (young professional managing debt, couple budgeting shared bills) and empathy maps from research prompts.",
            "Define Information Architecture (sitemap), navigation hierarchy, and core user flows in FigJam (onboarding, adding budgets, setting goals).",
            "Sketch low-fidelity wireframes for 6 core screens across desktop and mobile: Overview, Transactions, Budgets, Goals, Insights, Settings.",
            "Build semantic design tokens in Figma (calm color palette, typography scale, 8pt spacing, elevation, light & dark modes).",
            "Create reusable auto-layout components with variants: KPI stat cards, budget progress bars, transaction rows, filter chips, modals.",
            "Design high-fidelity screens for Onboarding + Bank Sync flow and Monthly Budget Overview with clear empty/error states.",
            "Design high-fidelity screens for Category Drill-Down, Savings Goals, and Recurring Bills Calendar with responsive mobile layouts.",
            "Build an interactive clickable Figma prototype connecting primary budget creation, edit, and goal-tracking user journeys.",
            "Run moderated usability walkthroughs with 3–5 peers on 3 core tasks; synthesize friction points into an affinity map and priority matrix.",
            "Complete WCAG 2.1 AA audit (contrast ratios, focus states, accessible chart labels/patterns for color-blindness) and refine UI.",
            "Produce developer handoff specs, a 10-slide UX case study deck, and a 5-minute prototype walkthrough published to GitHub.",
        ],
    },
    "sandeep-kasiraju": {
        "project": "Predictive Maintenance & Industrial Sensor Anomaly Detection",
        "projectDesc": "Develop an end-to-end machine learning pipeline on multivariate equipment telemetry to detect early anomalies, predict remaining useful life / failure risk, explain alerts with SHAP, and serve predictions via Streamlit.",
        "tools": "Python (pandas, scikit-learn, XGBoost, SHAP, Streamlit), Jupyter Notebook, Kaggle AI4I / NASA CMAPSS Dataset, Docker, GitHub",
        "tasks": [
            "Set up Python environment and download a public predictive maintenance sensor dataset (e.g., AI4I 2020 or NASA CMAPSS); write data dictionary.",
            "Audit sensor streams for missing values, stuck sensors, extreme noise, class imbalance, and unit consistency.",
            "Perform EDA examining temperature, torque, vibration/RPM distributions across healthy vs. failing machine cycles.",
            "Engineer rolling statistics (mean, std, min/max, rate-of-change deltas) and interaction features while preventing future data leakage.",
            "Design proper grouped/time-based train/validation/test splits so observations from the same machine cycle do not leak across splits.",
            "Train unsupervised anomaly detector (Isolation Forest) and baseline supervised classifiers (Logistic Regression, Random Forest).",
            "Train tuned XGBoost/LightGBM failure predictors optimizing PR-AUC, recall at fixed false-alarm budget, and cost-weighted thresholds.",
            "Apply SHAP explanations to identify which sensor drifts drive specific machine alerts and generate human-readable alert reasons.",
            "Build a reusable inference pipeline (`predict_maintenance.py`) saving preprocessors/models via joblib and scoring batch CSV logs.",
            "Create an interactive Streamlit Maintenance Dashboard where engineers inspect fleet risk rankings, sensor trends, and SHAP plots.",
            "Package model card, alert-fatigue cost analysis, Docker container, and unit tests for feature-engineering functions.",
            "Write a 3-page Technical & Business Impact Report, polish notebooks, commit requirements/README, and publish to GitHub.",
        ],
    },
    "surendar-mourougan": {
        "project": "URL Shortener & Click Analytics Platform (FastAPI / Node + Redis)",
        "projectDesc": "Build a fast, reliable link-shortening web service supporting custom aliases, Base62 code generation, Redis redirect caching, expiration rules, asynchronous click analytics, and a management dashboard.",
        "tools": "Node.js / Express or Python FastAPI, PostgreSQL / SQLite, Redis, HTML/CSS/JS or React, Docker, Jest / PyTest, GitHub",
        "tasks": [
            "Define functional/non-functional requirements, redirect latency goals, collision-free code strategy, and OpenAPI schema.",
            "Scaffold repo with Docker Compose (database + Redis), linting, environment validation, and `/health` endpoint.",
            "Design relational schema for Users, ShortLinks (code, target_url, expires_at, is_active), and ClickEvents (timestamp, referrer, device).",
            "Implement Base62 encoding/unique short-code generator, custom alias validation, and URL safety/format checks.",
            "Build authenticated CRUD APIs to create, list, edit, pause, and delete short links with optional expiration dates.",
            "Implement the high-speed `GET /:code` redirect route backed by Redis read-through caching and proper 301/302/404/410 responses.",
            "Add asynchronous/non-blocking click event logging capturing anonymized IP hash, referrer, user-agent category, and country proxy.",
            "Build analytics endpoints aggregating total clicks, unique visitors, daily trend series, top referrers, and device breakdowns.",
            "Develop a clean web dashboard to shorten URLs, copy QR/short links, inspect live click charts, and manage active/expired links.",
            "Add sliding-window rate limiting, abuse protection (blocked schemes/self-redirect loops), and automated unit/integration tests.",
            "Benchmark redirect throughput and p95 latency with Redis warm vs. cold cache; document bottlenecks and optimizations.",
            "Create Dockerfile, README with architecture diagram and setup guide, push repo to GitHub, and record a 5-minute demo.",
        ],
    },
    "venkata-siva-reddy-duggempudi": {
        "project": "Developer API Gateway & Rate-Limiting Reverse Proxy Service",
        "projectDesc": "Engineer a configurable API gateway service featuring dynamic route forwarding, token-bucket/sliding-window rate limiting, API key authentication, circuit breakers, request tracing, and a live traffic metrics dashboard.",
        "tools": "Node.js / TypeScript or Go/Python FastAPI, Redis, PostgreSQL / SQLite, Docker, Prometheus / Grafana or Web UI, GitHub",
        "tasks": [
            "Define gateway architecture, routing configuration schema, rate-limit algorithms, and failure-handling requirements.",
            "Scaffold gateway service + 2 sample upstream mock APIs using Docker Compose and Redis for distributed counters.",
            "Implement dynamic YAML/JSON/DB route matching (path prefix, HTTP method, header stripping, upstream forwarding).",
            "Build API key provisioning and verification middleware using hashed keys, expiration timestamps, and route-level scopes.",
            "Implement token-bucket and sliding-window rate limiters backed by Redis Lua scripts/atomic ops with standard `X-RateLimit-*` headers.",
            "Add upstream timeout policies, retry with jitter for idempotent GET requests, and a circuit breaker (Closed → Open → Half-Open).",
            "Implement correlation/trace ID propagation, structured JSON access logs, and payload-size enforcement guards.",
            "Expose `/metrics` endpoint tracking request counts, status classes, upstream latency histograms, rate-limit drops, and breaker state.",
            "Build a lightweight admin dashboard to manage routes/API keys, view live traffic metrics, and inspect recent error logs.",
            "Write automated unit and integration tests covering burst rate limiting, circuit-breaker recovery, and malformed upstream responses.",
            "Run load tests comparing gateway overhead latency and verifying graceful degradation when an upstream service goes down.",
            "Write architecture docs, configuration reference, Docker Compose guide, and demo video; publish repository to GitHub.",
        ],
    },
    "madhav-tumuluri": {
        "project": "Corporate FP&A Rolling Forecast, Variance & Cash Flow Model",
        "projectDesc": "Build an integrated three-statement financial model (P&L, Balance Sheet, Cash Flow) with dynamic scenario toggles, automated actual-vs-budget variance analysis, working-capital tracking, and an executive FP&A dashboard.",
        "tools": "Excel (Dynamic Arrays, Power Query, Sensitivity Tables), Power BI Desktop, Python (optional pandas validation), Google Slides, GitHub",
        "tasks": [
            "Define FP&A modeling scope, chart of accounts structure, fiscal calendar, and select public company historical financials (SEC 10-K/CSV).",
            "Extract and normalize 3 years of historical Income Statement, Balance Sheet, and Cash Flow data into clean staging tabs.",
            "Audit accounting tie-outs (Assets = Liabilities + Equity, Net Income flow-through, Cash bridge) and document assumptions log.",
            "Build dynamic driver-based revenue, COGS, OpEx, and headcount forecast schedules with monthly granularity for FY+1.",
            "Build working-capital schedules (AR/DSO, Inventory/DIO, AP/DPO), CapEx/depreciation waterfall, and debt/interest amortization.",
            "Link full 3-statement integrated model with zero circular errors and automated balance-check flags across every period.",
            "Add Base, Upside, and Downside scenario selector switches plus two-way sensitivity tables (Revenue Growth × Gross Margin).",
            "Create a Budget-vs-Actuals Variance Analysis tab featuring Price/Volume/Mix decomposition and automated RAG materiality flags.",
            "Build an executive KPI summary calculating EBITDA Margin, Free Cash Flow, Cash Runway, ROIC, ROE, and Leverage ratios.",
            "Design an interactive Power BI FP&A Dashboard visualizing revenue bridges, waterfall variance charts, and cash-flow trends.",
            "Perform full model audit (formula tracing, stress tests, error checks) and write a 3-page CFO Financial Review Memo.",
            "Prepare a 10-slide Board Financial Pack, document refresh instructions, and publish workbook + exports to GitHub.",
        ],
    },
    "veda-prakash-chiliveru": {
        "project": "Multimodal Medical Image Classification & Explainability Pipeline",
        "projectDesc": "Train, calibrate, and evaluate a deep-learning image classifier on public medical imaging data (e.g., chest X-ray or skin lesion), add Grad-CAM visual heatmaps for clinician interpretability, and serve via FastAPI + Streamlit.",
        "tools": "Python, PyTorch (torchvision / timm), scikit-learn, OpenCV, Grad-CAM, FastAPI, Streamlit, Docker, GitHub",
        "tasks": [
            "Select a public de-identified medical imaging dataset (e.g., Chest X-Ray Pneumonia / MedMNIST), define clinical-risk disclaimer, and inspect splits.",
            "Perform image EDA: class balance, resolution distributions, corrupt/blank scans, duplicates, and patient-level leakage checks.",
            "Build deterministic PyTorch `Dataset`/`DataLoader` pipelines with medically safe augmentations (avoid invalid flips/crops).",
            "Train a baseline transfer-learning CNN (ResNet18 / EfficientNet-B0) with class-weighted loss and track metrics across epochs.",
            "Train and compare a second backbone (e.g., DenseNet121 / ConvNeXt-Tiny) with learning-rate scheduling and mixed-precision/early stopping.",
            "Evaluate AUROC, PR-AUC, sensitivity at high specificity, confusion matrices, and probability calibration (reliability curves + Brier score).",
            "Implement Grad-CAM / Integrated Gradients visual saliency overlays highlighting image regions influencing each prediction.",
            "Perform error analysis inspecting worst false positives/false negatives and testing robustness against brightness/blur shifts.",
            "Export best checkpoint (TorchScript / ONNX) and build a FastAPI inference endpoint with image validation and uncertainty flags.",
            "Build an interactive Streamlit viewer displaying uploaded scan, class probability bars, calibrated confidence, and Grad-CAM overlay.",
            "Write automated unit tests for preprocessing/API validation and create a comprehensive Model Card (intended use, limitations, bias).",
            "Containerize inference service with Docker, polish README with evaluation charts and demo video, and push repository to GitHub.",
        ],
    },
    "ananya-gorre": {
        "project": "End-to-End Customer Support Intent & Multilingual Triage Engine",
        "projectDesc": "Fine-tune and benchmark lightweight transformer models to classify multilingual customer support requests by intent, urgency, and language—complete with drift monitoring hooks, ONNX optimization, and a FastAPI + UI demo.",
        "tools": "Python, HuggingFace Transformers, PyTorch, scikit-learn, ONNX Runtime, FastAPI, Streamlit, Docker, GitHub",
        "tasks": [
            "Acquire a public multilingual intent/ticket dataset, define routing taxonomy (billing, outage, account, feature), and set F1/latency targets.",
            "Perform text EDA: language distribution, token lengths, class imbalance, noisy characters, and near-duplicate leakage removal.",
            "Build a fast classical baseline (TF-IDF + Logistic Regression / LinearSVC) to establish a clear accuracy/latency benchmark.",
            "Fine-tune a compact multilingual transformer (e.g., DistilBERT-multilingual / XLM-RoBERTa-base) using HuggingFace Trainer.",
            "Address minority urgent classes via focal/weighted loss or threshold tuning; measure macro-F1 and per-language breakdown.",
            "Conduct error analysis on misclassified cross-lingual tickets and test robustness to typos, emojis, and code-switched text.",
            "Export the fine-tuned model to ONNX and apply dynamic quantization; benchmark CPU inference latency and memory savings.",
            "Add confidence calibration and low-confidence fallback routing to human review queues plus simple input-drift statistics logging.",
            "Build a FastAPI service supporting single and batch classification endpoints with Pydantic schemas and structured logging.",
            "Create a Streamlit Triage Demo UI displaying predicted intent, urgency pill, language detection, confidence score, and queue route.",
            "Write pytest suites covering text preprocessing, ONNX vs. PyTorch output parity, API error paths, and PII masking.",
            "Containerize with Docker, write Model Card & deployment docs, and publish the complete repo and demo video to GitHub.",
        ],
    },
    "vsb-rao": {
        "project": "MLOps Model Registry, Automated Training & Drift Monitoring System",
        "projectDesc": "Design a production-style MLOps pipeline demonstrating automated data validation, experiment tracking, model promotion gates, containerized REST serving, and statistical data/prediction drift monitoring.",
        "tools": "Python, MLflow, scikit-learn, Evidently AI, FastAPI, Docker Compose, GitHub Actions, PyTest",
        "tasks": [
            "Select a tabular classification problem (e.g., credit default or demand risk), define MLOps architecture diagram, and set promotion gates.",
            "Scaffold repository layout (`src/`, `configs/`, `tests/`, `pipelines/`) with Docker Compose running a local MLflow Tracking Server.",
            "Build deterministic data ingestion and validation checks (schema contract, null bounds, distribution sanity) before training.",
            "Implement modular config-driven training pipeline logging parameters, metrics, ROC/PR plots, and artifacts to MLflow.",
            "Train multiple candidate models (Logistic Regression, Random Forest, Gradient Boosting) and execute hyperparameter sweeps.",
            "Implement automated model-evaluation gate that compares champion vs. challenger models and registers winners in MLflow Model Registry.",
            "Build a FastAPI serving service that dynamically loads the `@production` MLflow alias, logs predictions, and supports schema validation.",
            "Build a drift-monitoring job using Evidently AI comparing live/simulated shifted batch inputs against training reference distributions.",
            "Create an automated retraining trigger workflow that flags drift breaches, runs candidate training, and emits an approval report.",
            "Write unit/integration tests covering preprocessing parity, model loading, API health/predict routes, and drift report generation.",
            "Configure GitHub Actions CI to lint, run tests, validate pipeline scripts on sample data, and build the serving Docker image.",
            "Author an MLOps Architecture & Runbook Guide (rollback, promotion, monitoring SOP) and publish the full repo to GitHub.",
        ],
    },
    "ajay-varma-uppalapate": {
        "project": "Financial News & Earnings Sentiment Signal Pipeline (NLP + Backtest)",
        "projectDesc": "Build an automated NLP pipeline that ingests public financial news/earnings text, scores domain-specific sentiment (FinBERT), aggregates ticker-level signals, and evaluates correlations against historical price returns.",
        "tools": "Python (pandas, HuggingFace / FinBERT, scikit-learn), SQLite / DuckDB, Plotly / Streamlit, Docker, GitHub",
        "tasks": [
            "Define research scope, choose a basket of public equities, and gather historical financial news headlines + daily OHLCV price CSVs.",
            "Clean and deduplicate news items: normalize ticker mappings, strip syndicated repeats, align timestamps strictly to market-close cutoffs.",
            "Store aligned news and market-price series in SQLite/DuckDB and build SQL views preventing look-ahead timestamp leakage.",
            "Build a baseline lexicon sentiment scorer (VADER / Loughran-McDonald) and compare coverage on financial phrasing.",
            "Run FinBERT (pretrained financial transformer) inference in batches to produce positive/neutral/negative probabilities per article.",
            "Aggregate article scores into daily ticker-level sentiment features (volume-weighted score, sentiment momentum, disagreement/dispersion).",
            "Perform EDA inspecting sentiment spikes around major earnings/macro dates, abnormal returns, and sector-level correlations.",
            "Evaluate predictive signal strength via simple out-of-sample classification/regression and walk-forward signal-bucket return comparisons.",
            "Add clear transaction-cost/slippage caveats and risk metrics (volatility, max drawdown, hit rate) with explicit non-investment-advice notice.",
            "Build an interactive Streamlit Dashboard letting users pick a ticker, overlay sentiment vs. price, and read top positive/negative headlines.",
            "Write automated tests verifying zero look-ahead bias, timezone alignment, and reproducible pipeline reruns.",
            "Containerize pipeline/UI with Docker, write a 3-page Research Summary & README, and push complete project to GitHub.",
        ],
    },
}

def main():
    wb = openpyxl.load_workbook(EXCEL_PATH, data_only=True)
    candidates = []
    seen_slugs = set()

    for sheetname in wb.sheetnames:
        ws = wb[sheetname]
        company = "IPEOPLE CAREER LLC" if "ipeople" in sheetname.lower() else "BRIDGEPOINT CAREERS LLC"
        for r_idx in range(3, ws.max_row + 1):
            raw_name = ws.cell(r_idx, 1).value
            raw_title = ws.cell(r_idx, 2).value
            raw_resp = ws.cell(r_idx, 3).value
            if not raw_name or not str(raw_name).strip():
                continue

            name = clean_text(raw_name)
            raw_title_clean = clean_text(raw_title)
            title = TITLE_FIXES.get(raw_title_clean, raw_title_clean)
            slug = slugify(name)

            if slug in seen_slugs:
                raise ValueError(f"Duplicate slug detected: {slug} ({name})")
            seen_slugs.add(slug)

            if slug not in PROJECT_TEMPLATES:
                raise KeyError(f"Missing PROJECT_TEMPLATE for slug: {slug} ({name})")

            tmpl = PROJECT_TEMPLATES[slug]
            if len(tmpl["tasks"]) != 12:
                raise ValueError(f"{slug} has {len(tmpl['tasks'])} tasks, expected 12")

            candidates.append({
                "name": name,
                "jobTitle": title,
                "company": company,
                "slug": slug,
                "project": tmpl["project"],
                "projectDesc": tmpl["projectDesc"],
                "tools": tmpl["tools"],
                "responsibilities": parse_responsibilities(raw_resp, slug),
                "weekTasks": tmpl["tasks"],
            })

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(candidates, f, indent=2, ensure_ascii=False)

    # Summary stats
    by_company = {}
    for c in candidates:
        by_company[c["company"]] = by_company.get(c["company"], 0) + 1
    print(f"Generated {len(candidates)} December 2026 candidates -> {OUTPUT_JSON}")
    for comp, cnt in by_company.items():
        print(f"  {comp}: {cnt}")
    print(f"Unused templates: {sorted(set(PROJECT_TEMPLATES) - seen_slugs)}")

if __name__ == "__main__":
    main()
