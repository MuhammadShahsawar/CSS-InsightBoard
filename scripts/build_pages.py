#!/usr/bin/env python3
"""Generate InsightBoard multi-page HTML files with shared shell."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://insightboard.roboticela.com"

NAV_SECTIONS = [
    ("Main", [
        ("dashboard", "index.html", "dashboard.svg", "Dashboard"),
        ("analytics", "analytics.html", "analytics.svg", "Analytics"),
        ("customers", "customers.html", "customers.svg", "Customers"),
        ("projects", "projects.html", "projects.svg", "Projects"),
        ("invoices", "invoices.html", "invoices.svg", "Invoices"),
    ]),
    ("Insights", [
        ("reports", "reports.html", "reports.svg", "Reports"),
        ("calendar", "calendar.html", "calendar.svg", "Calendar"),
        ("messages", "messages.html", "messages.svg", "Messages"),
        ("notifications", "notifications.html", "notifications.svg", "Notifications"),
        ("team", "team.html", "team.svg", "Team"),
        ("files", "files.html", "files.svg", "Files"),
    ]),
    ("System", [
        ("settings", "settings.html", "settings.svg", "Settings"),
        ("help", "help.html", "help.svg", "Help"),
    ]),
]


def icon(name: str, size: int = 20, extra_class: str = "") -> str:
    cls = f"icon icon--{name}"
    if extra_class:
        cls += f" {extra_class}"
    return f'<span class="{cls}" style="--icon-size: {size}px" aria-hidden="true"></span>'


LOGO_SIDEBAR = """          <img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light sidebar__logo" width="36" height="36">
          <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark sidebar__logo" width="36" height="36">"""

LOGO_SMALL = """          <img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light" width="20" height="20">
          <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark" width="20" height="20">"""


def render_nav(active: str) -> str:
    lines = []
    for label, items in NAV_SECTIONS:
        lines.append(f'        <span class="sidebar__section-label">{label}</span>')
        for key, href, icon_file, text in items:
            cls = "sidebar__link"
            extra = ""
            if key == active:
                cls += " sidebar__link--active"
                extra = ' aria-current="page"'
            lines.append(
                f'        <a href="{href}" class="{cls}"{extra}>\n'
                f"          {icon(icon_file.replace('.svg', ''), 20)}\n"
                f"          {text}\n"
                f"        </a>"
            )
    lines.append('        <div class="theme-switch theme-switch--sidebar" role="radiogroup" aria-label="Color theme">')
    lines.append('          <label for="theme-light" class="theme-switch__btn">')
    lines.append(f"            {icon('sun', 16)}")
    lines.append("            <span>Light</span>")
    lines.append("          </label>")
    lines.append('          <label for="theme-dark" class="theme-switch__btn">')
    lines.append(f"            {icon('moon', 16)}")
    lines.append("            <span>Dark</span>")
    lines.append("          </label>")
    lines.append("        </div>")
    lines.append('        <a href="index.html" class="sidebar__link sidebar__link--logout">')
    lines.append(f"          {icon('logout', 20)}")
    lines.append("          Log Out")
    lines.append("        </a>")
    return "\n".join(lines)


def render_shell(
    *,
    title: str,
    description: str,
    canonical: str,
    breadcrumb: str,
    active: str,
    content: str,
) -> str:
    nav = render_nav(active)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{description}">
  <meta name="keywords" content="analytics dashboard, HTML5, CSS3, static UI, SaaS dashboard">
  <meta name="author" content="Roboticela">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#111827">
  <meta name="robots" content="index, follow">
  <title>{title}</title>
  <link rel="canonical" href="{canonical}">
  <link rel="manifest" href="site.webmanifest">
  <link rel="icon" href="assets/favicon/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:site_name" content="InsightBoard">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <input type="radio" name="theme" id="theme-light" class="theme-switch__input" value="light">
  <input type="radio" name="theme" id="theme-dark" class="theme-switch__input" value="dark">

  <div class="app">
    <aside class="sidebar" id="sidebar" aria-label="Main navigation">
      <div class="sidebar__header">
        <a href="index.html" aria-label="InsightBoard home">
{LOGO_SIDEBAR}
        </a>
        <a href="index.html" class="sidebar__brand">InsightBoard</a>
        <a href="#" class="sidebar__close" aria-label="Close navigation menu">✕</a>
      </div>
      <nav class="sidebar__nav" aria-label="Dashboard navigation">
{nav}
      </nav>
      <div class="sidebar__footer"><p>InsightBoard v1.0.0</p></div>
    </aside>

    <a href="#" class="sidebar-overlay" aria-hidden="true" tabindex="-1"></a>

    <header class="topnav" role="banner">
      <div class="topnav__left">
        <a href="#sidebar" class="topnav__menu-toggle" aria-label="Open navigation menu">
          {icon("menu", 20)}
        </a>
        <nav class="topnav__breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Workspace</a>
          <span class="topnav__breadcrumb-sep" aria-hidden="true">/</span>
          <span class="topnav__breadcrumb-current">{breadcrumb}</span>
        </nav>
        <div class="topnav__search" role="search">
          {icon("search", 18, "topnav__search-icon")}
          <label for="search" class="sr-only">Search dashboard</label>
          <input type="search" id="search" class="topnav__search-input" placeholder="Search metrics, reports, team…" autocomplete="off">
        </div>
      </div>
      <div class="topnav__right">
        <time class="topnav__date" datetime="2026-07-08">Wednesday, July 8, 2026</time>
        <div class="topnav__workspace" aria-label="Current workspace">
{LOGO_SMALL}
          <span>NovaScale</span>
        </div>
        <div class="theme-switch" role="radiogroup" aria-label="Color theme">
          <label for="theme-light" class="theme-switch__btn">
            {icon("sun", 16)}
            <span>Light</span>
          </label>
          <label for="theme-dark" class="theme-switch__btn">
            {icon("moon", 16)}
            <span>Dark</span>
          </label>
        </div>
        <a href="notifications.html" class="topnav__icon-btn topnav__icon-btn--notify" aria-label="Notifications, 3 unread">
          {icon("notifications", 20)}
          <span class="topnav__badge-dot" aria-hidden="true"></span>
        </a>
        <a href="messages.html" class="topnav__icon-btn" aria-label="Messages">
          {icon("messages", 20)}
        </a>
        <div class="topnav__profile" role="group" aria-label="User profile">
          <div class="topnav__avatar" aria-hidden="true">MR</div>
          <div class="topnav__profile-info">
            <div class="topnav__profile-name">Maya Rivera</div>
            <div class="topnav__profile-role">Product Lead</div>
          </div>
        </div>
      </div>
    </header>

    <main class="main" id="main-content">
      <div class="main__inner">
{content}
        <footer class="site-footer" role="contentinfo">
          <div class="site-footer__inner">
            <div class="site-footer__top">
              <div class="flex items-center gap-3">
                <img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light" width="28" height="28">
                <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark" width="28" height="28">
                <span class="font-semibold">InsightBoard</span>
              </div>
              <nav class="site-footer__nav" aria-label="Footer navigation">
                <a href="index.html">Home</a>
                <a href="docs/">Documentation</a>
                <a href="help.html">Help</a>
                <a href="settings.html">Settings</a>
              </nav>
            </div>
            <div class="site-footer__bottom">
              <p>© 2026 InsightBoard. Made by <a href="https://roboticela.com">Roboticela</a>. All rights reserved.</p>
              <span class="site-footer__version">v1.0.0</span>
            </div>
          </div>
        </footer>
      </div>
    </main>
  </div>
</body>
</html>
"""


def page_hero(title: str, subtitle: str, actions: str = "") -> str:
    actions_html = f'\n          <div class="page-hero__actions">{actions}</div>' if actions else ""
    return f"""
        <section class="page-hero" aria-labelledby="page-heading">
          <div>
            <h1 class="page-hero__title" id="page-heading">{title}</h1>
            <p class="page-hero__subtitle">{subtitle}</p>
          </div>{actions_html}
        </section>"""


# Page content definitions (concise but complete sections per page)
PAGES = {
    "analytics": {
        "file": "analytics.html",
        "title": "Analytics — InsightBoard",
        "description": "Deep analytics and performance metrics for your business on InsightBoard.",
        "breadcrumb": "Analytics",
        "content": page_hero(
            "Analytics",
            "Explore detailed performance metrics, conversion funnels, and engagement data across all channels.",
            '<button type="button" class="btn btn--primary">Download Report</button><button type="button" class="btn btn--outline">Custom Range</button>',
        )
        + """
        <section aria-labelledby="analytics-stats">
          <header class="section-header"><h2 class="section-header__title" id="analytics-stats">Performance Metrics</h2></header>
          <div class="stats-grid">
            <article class="stat-card"><div class="stat-card__top"><div class="stat-card__icon"><span class="icon icon--stat-revenue" style="--icon-size: 22px" aria-hidden="true"></span></div><span class="stat-card__trend trend-up">↑ 9.2%</span></div><div class="stat-card__value">3.8%</div><div class="stat-card__label">Bounce Rate</div><p class="stat-card__desc">Down from 4.2% last month</p></article>
            <article class="stat-card"><div class="stat-card__top"><div class="stat-card__icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg></div><span class="stat-card__trend trend-up">↑ 14%</span></div><div class="stat-card__value">2m 48s</div><div class="stat-card__label">Avg. Session</div><p class="stat-card__desc">Engagement time per visit</p></article>
            <article class="stat-card"><div class="stat-card__top"><div class="stat-card__icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 3v18h18"/><path d="M7 16l4-8 4 5 5-9"/></svg></div><span class="stat-card__trend trend-up">↑ 6.1%</span></div><div class="stat-card__value">5.2</div><div class="stat-card__label">Pages / Session</div><p class="stat-card__desc">Average page depth</p></article>
            <article class="stat-card"><div class="stat-card__top"><div class="stat-card__icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg></div><span class="stat-card__trend trend-down">↓ 2.3%</span></div><div class="stat-card__value">34.2%</div><div class="stat-card__label">Return Rate</div><p class="stat-card__desc">Returning visitor percentage</p></article>
          </div>
        </section>
        <section aria-labelledby="analytics-charts">
          <header class="section-header"><h2 class="section-header__title" id="analytics-charts">Traffic Analysis</h2></header>
          <div class="charts-grid">
            <article class="card chart-card charts-grid__item--wide"><div class="card__header"><div><h3 class="card__title">Weekly Visitors</h3><p class="card__subtitle">Last 7 days</p></div></div>
              <div class="bar-chart" role="img" aria-label="Weekly visitor bar chart"><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--1"></div><span class="bar-chart__label">Mon</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--3"></div><span class="bar-chart__label">Tue</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--5"></div><span class="bar-chart__label">Wed</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--4"></div><span class="bar-chart__label">Thu</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--6"></div><span class="bar-chart__label">Fri</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--2"></div><span class="bar-chart__label">Sat</span></div><div class="bar-chart__group"><div class="bar-chart__bar bar-chart__bar--1"></div><span class="bar-chart__label">Sun</span></div></div>
            </article>
            <article class="card chart-card charts-grid__item--narrow"><div class="card__header"><div><h3 class="card__title">Device Split</h3></div></div>
              <div class="h-bar-chart"><div class="h-bar-chart__row"><div class="h-bar-chart__header"><span>Desktop</span><span>42%</span></div><div class="h-bar-chart__track"><div class="h-bar-chart__fill h-bar-chart__fill--1"></div></div></div><div class="h-bar-chart__row"><div class="h-bar-chart__header"><span>Mobile</span><span>28%</span></div><div class="h-bar-chart__track"><div class="h-bar-chart__fill h-bar-chart__fill--2"></div></div></div><div class="h-bar-chart__row"><div class="h-bar-chart__header"><span>Tablet</span><span>18%</span></div><div class="h-bar-chart__track"><div class="h-bar-chart__fill h-bar-chart__fill--3"></div></div></div></div>
            </article>
          </div>
        </section>""",
    },
    "customers": {
        "file": "customers.html",
        "title": "Customers — InsightBoard",
        "description": "Manage and monitor your customer base on InsightBoard.",
        "breadcrumb": "Customers",
        "content": page_hero("Customers", "View customer profiles, segments, and lifecycle metrics across your organization.")
        + """
        <section aria-labelledby="customers-table">
          <header class="section-header section-header--row"><div><h2 class="section-header__title" id="customers-table">Customer Directory</h2><p class="section-header__subtitle">12,847 active subscribers</p></div><button type="button" class="btn btn--sm btn--primary">Add Customer</button></header>
          <div class="table-wrapper table-card"><table class="data-table"><caption class="sr-only">Customer directory</caption><thead><tr><th scope="col">Customer</th><th scope="col">Plan</th><th scope="col">Joined</th><th scope="col">Status</th><th scope="col">LTV</th></tr></thead><tbody>
            <tr><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">SK</div><span>Sarah Kim</span></div></td><td>Enterprise</td><td><time datetime="2024-03-12">Mar 12, 2024</time></td><td><span class="badge badge--success">Active</span></td><td class="data-table__amount">$48,200</td></tr>
            <tr><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">JL</div><span>James Liu</span></div></td><td>Professional</td><td><time datetime="2024-08-01">Aug 1, 2024</time></td><td><span class="badge badge--success">Active</span></td><td class="data-table__amount">$22,680</td></tr>
            <tr><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">AP</div><span>Amara Patel</span></div></td><td>Starter</td><td><time datetime="2025-01-15">Jan 15, 2025</time></td><td><span class="badge badge--warning">Trial</span></td><td class="data-table__amount">$1,490</td></tr>
            <tr><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">RC</div><span>Ryan Cooper</span></div></td><td>Professional</td><td><time datetime="2023-11-20">Nov 20, 2023</time></td><td><span class="badge badge--success">Active</span></td><td class="data-table__amount">$31,400</td></tr>
            <tr><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">EN</div><span>Elena Novak</span></div></td><td>Enterprise</td><td><time datetime="2025-06-02">Jun 2, 2025</time></td><td><span class="badge badge--info">Onboarding</span></td><td class="data-table__amount">$8,900</td></tr>
          </tbody></table>
          <nav class="pagination" aria-label="Customers pagination"><span class="pagination__info">Showing 1–5 of 12,847</span><div class="pagination__controls"><span class="pagination__btn pagination__btn--active">1</span><a href="#" class="pagination__btn">2</a><a href="#" class="pagination__btn">Next →</a></div></nav>
          </div>
        </section>""",
    },
    "projects": {
        "file": "projects.html",
        "title": "Projects — InsightBoard",
        "description": "Track active projects, deadlines, and team assignments on InsightBoard.",
        "breadcrumb": "Projects",
        "content": page_hero("Projects", "Manage all active initiatives, track progress, and monitor deadlines.", '<button type="button" class="btn btn--primary">New Project</button>')
        + """
        <div class="projects-grid">
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">Platform Redesign</h3><p class="project-card__meta">Product · Q3 2026</p></div><span class="badge badge--priority-high">High</span></div><div class="project-card__progress-label"><span>Progress</span><span>78%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:78%;width:78%;"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">MR</div><div class="project-card__member" aria-hidden="true">JL</div></div><span class="project-card__deadline">Due Aug 15</span></div></article>
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">API Integration</h3><p class="project-card__meta">Engineering · Q3 2026</p></div><span class="badge badge--priority-medium">Medium</span></div><div class="project-card__progress-label"><span>Progress</span><span>52%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:52%;width:52%;background-color:var(--chart-2);"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">AP</div><div class="project-card__member" aria-hidden="true">RC</div></div><span class="project-card__deadline">Due Sep 1</span></div></article>
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">Marketing Campaign</h3><p class="project-card__meta">Marketing · Q3 2026</p></div><span class="badge badge--priority-low">Low</span></div><div class="project-card__progress-label"><span>Progress</span><span>34%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:34%;width:34%;background-color:var(--chart-3);"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">EN</div></div><span class="project-card__deadline">Due Oct 30</span></div></article>
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">Security Audit</h3><p class="project-card__meta">Engineering · Q3 2026</p></div><span class="badge badge--priority-high">High</span></div><div class="project-card__progress-label"><span>Progress</span><span>91%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:91%;width:91%;"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">JL</div></div><span class="project-card__deadline">Due Jul 20</span></div></article>
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">Mobile App v2</h3><p class="project-card__meta">Product · Q4 2026</p></div><span class="badge badge--priority-medium">Medium</span></div><div class="project-card__progress-label"><span>Progress</span><span>18%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:18%;width:18%;background-color:var(--chart-4);"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">SK</div><div class="project-card__member" aria-hidden="true">MR</div></div><span class="project-card__deadline">Due Dec 1</span></div></article>
          <article class="project-card"><div class="project-card__header"><div><h3 class="project-card__title">Data Migration</h3><p class="project-card__meta">Operations · Q3 2026</p></div><span class="badge badge--priority-low">Low</span></div><div class="project-card__progress-label"><span>Progress</span><span>65%</span></div><div class="progress-bar"><div class="progress-bar__fill" style="--progress:65%;width:65%;background-color:var(--chart-5);"></div></div><div class="project-card__footer"><div class="project-card__members"><div class="project-card__member" aria-hidden="true">RC</div></div><span class="project-card__deadline">Due Aug 30</span></div></article>
        </div>""",
    },
    "invoices": {
        "file": "invoices.html",
        "title": "Invoices — InsightBoard",
        "description": "View and manage billing invoices on InsightBoard.",
        "breadcrumb": "Invoices",
        "content": page_hero("Invoices", "Track billing history, payment status, and outstanding balances.")
        + """
        <div class="table-wrapper table-card"><table class="data-table"><caption class="sr-only">All invoices</caption><thead><tr><th scope="col">Invoice</th><th scope="col">Customer</th><th scope="col">Date</th><th scope="col">Due</th><th scope="col">Status</th><th scope="col">Amount</th></tr></thead><tbody>
          <tr><td>INV-2026-0742</td><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">NS</div><span>NovaScale</span></div></td><td><time datetime="2026-07-01">Jul 1</time></td><td><time datetime="2026-07-31">Jul 31</time></td><td><span class="badge badge--success">Paid</span></td><td class="data-table__amount">$12,400</td></tr>
          <tr><td>INV-2026-0741</td><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">SK</div><span>Sarah Kim</span></div></td><td><time datetime="2026-06-01">Jun 1</time></td><td><time datetime="2026-06-30">Jun 30</time></td><td><span class="badge badge--success">Paid</span></td><td class="data-table__amount">$4,280</td></tr>
          <tr><td>INV-2026-0740</td><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">JL</div><span>James Liu</span></div></td><td><time datetime="2026-05-01">May 1</time></td><td><time datetime="2026-05-31">May 31</time></td><td><span class="badge badge--success">Paid</span></td><td class="data-table__amount">$1,890</td></tr>
          <tr><td>INV-2026-0739</td><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">RC</div><span>Ryan Cooper</span></div></td><td><time datetime="2026-04-01">Apr 1</time></td><td><time datetime="2026-04-30">Apr 30</time></td><td><span class="badge badge--warning">Overdue</span></td><td class="data-table__amount">$9,780</td></tr>
          <tr><td>INV-2026-0738</td><td><div class="data-table__user"><div class="data-table__avatar" aria-hidden="true">AP</div><span>Amara Patel</span></div></td><td><time datetime="2026-03-01">Mar 1</time></td><td><time datetime="2026-03-31">Mar 31</time></td><td><span class="badge badge--info">Pending</span></td><td class="data-table__amount">$299</td></tr>
        </tbody></table>
        <nav class="pagination" aria-label="Invoices pagination"><span class="pagination__info">Showing 1–5 of 742</span><div class="pagination__controls"><span class="pagination__btn pagination__btn--active">1</span><a href="#" class="pagination__btn">2</a><a href="#" class="pagination__btn">Next →</a></div></nav></div>""",
    },
    "reports": {
        "file": "reports.html",
        "title": "Reports — InsightBoard",
        "description": "Generate and view business reports on InsightBoard.",
        "breadcrumb": "Reports",
        "content": page_hero("Reports", "Access pre-built reports and export data for your stakeholders.", '<button type="button" class="btn btn--primary">Create Report</button>')
        + """
        <div class="charts-grid">
          <article class="card charts-grid__item--half"><div class="card__header"><div><h3 class="card__title">Revenue Report</h3><p class="card__subtitle">Monthly · PDF</p></div><span class="badge badge--success">Ready</span></div><p class="text-sm text-muted">Comprehensive revenue breakdown by product, region, and channel.</p></article>
          <article class="card charts-grid__item--half"><div class="card__header"><div><h3 class="card__title">Customer Growth</h3><p class="card__subtitle">Quarterly · CSV</p></div><span class="badge badge--success">Ready</span></div><p class="text-sm text-muted">New customer acquisition and churn analysis.</p></article>
          <article class="card charts-grid__item--half"><div class="card__header"><div><h3 class="card__title">Team Performance</h3><p class="card__subtitle">Weekly · PDF</p></div><span class="badge badge--info">Generating</span></div><p class="text-sm text-muted">Individual and team KPI summaries.</p></article>
          <article class="card charts-grid__item--half"><div class="card__header"><div><h3 class="card__title">Traffic Analysis</h3><p class="card__subtitle">Monthly · CSV</p></div><span class="badge badge--neutral">Scheduled</span></div><p class="text-sm text-muted">Source, device, and geographic traffic data.</p></article>
        </div>
        <section aria-labelledby="sales-report" style="margin-block-start:var(--space-8);"><header class="section-header"><h2 class="section-header__title" id="sales-report">Sales Comparison</h2></header>
          <article class="card chart-card"><div class="sales-comparison"><div class="sales-comparison__row"><span class="sales-comparison__label">Enterprise</span><div class="sales-comparison__bars"><div class="sales-comparison__bar sales-comparison__bar--current" style="width:85%;"></div><div class="sales-comparison__bar sales-comparison__bar--previous" style="width:65%;"></div></div><span class="sales-comparison__value">$124K</span></div><div class="sales-comparison__row"><span class="sales-comparison__label">Professional</span><div class="sales-comparison__bars"><div class="sales-comparison__bar sales-comparison__bar--current" style="width:70%;"></div><div class="sales-comparison__bar sales-comparison__bar--previous" style="width:55%;"></div></div><span class="sales-comparison__value">$89K</span></div></div></article>
        </section>""",
    },
    "calendar": {
        "file": "calendar.html",
        "title": "Calendar — InsightBoard",
        "description": "View events, meetings, and deadlines on InsightBoard.",
        "breadcrumb": "Calendar",
        "content": page_hero("Calendar", "Schedule overview for July 2026 with meetings, deadlines, and team events.")
        + """
        <div class="calendar"><div class="calendar__header"><span class="calendar__month">July 2026</span><div class="calendar__nav" aria-hidden="true"><span class="calendar__nav-btn">←</span><span class="calendar__nav-btn">→</span></div></div>
          <div class="calendar__grid" role="grid" aria-label="July 2026 calendar">
            <div class="calendar__weekday" role="columnheader">Sun</div><div class="calendar__weekday" role="columnheader">Mon</div><div class="calendar__weekday" role="columnheader">Tue</div><div class="calendar__weekday" role="columnheader">Wed</div><div class="calendar__weekday" role="columnheader">Thu</div><div class="calendar__weekday" role="columnheader">Fri</div><div class="calendar__weekday" role="columnheader">Sat</div>
            <div class="calendar__day calendar__day--muted" role="gridcell">29</div><div class="calendar__day calendar__day--muted" role="gridcell">30</div><div class="calendar__day" role="gridcell">1</div><div class="calendar__day calendar__day--event" role="gridcell">2</div><div class="calendar__day" role="gridcell">3</div><div class="calendar__day" role="gridcell">4</div><div class="calendar__day calendar__day--event" role="gridcell">5</div>
            <div class="calendar__day" role="gridcell">6</div><div class="calendar__day" role="gridcell">7</div><div class="calendar__day calendar__day--today calendar__day--event" role="gridcell" aria-current="date">8</div><div class="calendar__day" role="gridcell">9</div><div class="calendar__day calendar__day--event" role="gridcell">10</div><div class="calendar__day" role="gridcell">11</div><div class="calendar__day" role="gridcell">12</div><div class="calendar__day" role="gridcell">13</div>
            <div class="calendar__day calendar__day--event" role="gridcell">14</div><div class="calendar__day" role="gridcell">15</div><div class="calendar__day" role="gridcell">16</div><div class="calendar__day" role="gridcell">17</div><div class="calendar__day" role="gridcell">18</div><div class="calendar__day" role="gridcell">19</div><div class="calendar__day calendar__day--event" role="gridcell">20</div>
            <div class="calendar__day" role="gridcell">21</div><div class="calendar__day" role="gridcell">22</div><div class="calendar__day" role="gridcell">23</div><div class="calendar__day" role="gridcell">24</div><div class="calendar__day" role="gridcell">25</div><div class="calendar__day" role="gridcell">26</div><div class="calendar__day" role="gridcell">27</div>
            <div class="calendar__day" role="gridcell">28</div><div class="calendar__day" role="gridcell">29</div><div class="calendar__day" role="gridcell">30</div><div class="calendar__day" role="gridcell">31</div><div class="calendar__day calendar__day--muted" role="gridcell">1</div><div class="calendar__day calendar__day--muted" role="gridcell">2</div>
          </div>
          <div class="calendar__events"><div class="calendar__event"><span class="calendar__event-dot calendar__event-dot--meeting" aria-hidden="true"></span> Team standup — 9:00 AM</div><div class="calendar__event"><span class="calendar__event-dot calendar__event-dot--deadline" aria-hidden="true"></span> Sprint review — 2:00 PM</div><div class="calendar__event"><span class="calendar__event-dot calendar__event-dot--review" aria-hidden="true"></span> Client demo — 4:30 PM</div><div class="calendar__event"><span class="calendar__event-dot calendar__event-dot--meeting" aria-hidden="true"></span> Q3 planning — Jul 10, 2:00 PM</div></div>
        </div>""",
    },
    "messages": {
        "file": "messages.html",
        "title": "Messages — InsightBoard",
        "description": "Team messages and conversations on InsightBoard.",
        "breadcrumb": "Messages",
        "content": page_hero("Messages", "Recent team conversations and direct messages.")
        + """
        <article class="card" style="padding:0;"><div class="message-list">
          <div class="message-item message-item--unread"><div class="message-item__avatar" aria-hidden="true">SK</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">Sarah Kim</span><time class="message-item__time" datetime="2026-07-08T10:30">10:30 AM</time></div><p class="message-item__preview">The Q3 roadmap looks great. Can we discuss the API timeline?</p></div></div>
          <div class="message-item"><div class="message-item__avatar" aria-hidden="true">JL</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">James Liu</span><time class="message-item__time" datetime="2026-07-08T09:15">9:15 AM</time></div><p class="message-item__preview">Deployment completed successfully. All systems operational.</p></div></div>
          <div class="message-item message-item--unread"><div class="message-item__avatar" aria-hidden="true">AP</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">Amara Patel</span><time class="message-item__time" datetime="2026-07-07T16:45">Yesterday</time></div><p class="message-item__preview">Updated the design system tokens. Ready for review.</p></div></div>
          <div class="message-item"><div class="message-item__avatar" aria-hidden="true">RC</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">Ryan Cooper</span><time class="message-item__time" datetime="2026-07-07T14:20">Yesterday</time></div><p class="message-item__preview">Customer feedback summary attached for your review.</p></div></div>
          <div class="message-item"><div class="message-item__avatar" aria-hidden="true">EN</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">Elena Novak</span><time class="message-item__time" datetime="2026-07-06T11:00">Jul 6</time></div><p class="message-item__preview">Welcome aboard! Looking forward to working with the team.</p></div></div>
          <div class="message-item message-item--unread"><div class="message-item__avatar" aria-hidden="true">MR</div><div class="message-item__body"><div class="message-item__header"><span class="message-item__name">Maya Rivera</span><time class="message-item__time" datetime="2026-07-05T15:30">Jul 5</time></div><p class="message-item__preview">Please review the sprint priorities before Friday's meeting.</p></div></div>
        </div></article>""",
    },
    "notifications": {
        "file": "notifications.html",
        "title": "Notifications — InsightBoard",
        "description": "Alerts and system notifications on InsightBoard.",
        "breadcrumb": "Notifications",
        "content": page_hero("Notifications", "Recent alerts, system updates, and workspace activity.")
        + """
        <article class="card" style="padding:0;"><div class="notification-list">
          <div class="notification-item"><div class="notification-item__icon notification-item__icon--success" aria-hidden="true">✓</div><div class="notification-item__content"><p class="notification-item__title">Invoice #INV-2026-0742 paid</p><p class="notification-item__desc">Payment of $12,400 received from NovaScale</p></div><time class="notification-item__time" datetime="2026-07-08T08:00">2h ago</time></div>
          <div class="notification-item"><div class="notification-item__icon notification-item__icon--info" aria-hidden="true">i</div><div class="notification-item__content"><p class="notification-item__title">New team member joined</p><p class="notification-item__desc">Elena Novak joined the Engineering department</p></div><time class="notification-item__time" datetime="2026-07-07T14:30">18h ago</time></div>
          <div class="notification-item"><div class="notification-item__icon notification-item__icon--warning" aria-hidden="true">!</div><div class="notification-item__content"><p class="notification-item__title">Storage threshold reached</p><p class="notification-item__desc">Workspace storage is at 68% capacity</p></div><time class="notification-item__time" datetime="2026-07-07T09:00">1d ago</time></div>
          <div class="notification-item"><div class="notification-item__icon notification-item__icon--success" aria-hidden="true">✓</div><div class="notification-item__content"><p class="notification-item__title">Project milestone completed</p><p class="notification-item__desc">Platform Redesign reached 75% completion</p></div><time class="notification-item__time" datetime="2026-07-06T16:45">2d ago</time></div>
          <div class="notification-item"><div class="notification-item__icon notification-item__icon--info" aria-hidden="true">i</div><div class="notification-item__content"><p class="notification-item__title">Server updated</p><p class="notification-item__desc">Production cluster upgraded to v3.2.1</p></div><time class="notification-item__time" datetime="2026-07-04T03:00">4d ago</time></div>
        </div></article>""",
    },
    "team": {
        "file": "team.html",
        "title": "Team — InsightBoard",
        "description": "Team members, roles, and performance on InsightBoard.",
        "breadcrumb": "Team",
        "content": page_hero("Team Members", "Your organization's key contributors and their performance.", '<button type="button" class="btn btn--primary">Invite Member</button>')
        + """
        <div class="team-grid">
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">MR</div><div><h3 class="team-card__name">Maya Rivera</h3><p class="team-card__role">Product Lead</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Product</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--success">Online</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:94%;"></div></div><span class="text-sm font-semibold">94%</span></div></article>
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">JL</div><div><h3 class="team-card__name">James Liu</h3><p class="team-card__role">Senior Engineer</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Engineering</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--success">Online</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:88%;"></div></div><span class="text-sm font-semibold">88%</span></div></article>
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">SK</div><div><h3 class="team-card__name">Sarah Kim</h3><p class="team-card__role">UX Designer</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Design</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--warning">Away</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:91%;"></div></div><span class="text-sm font-semibold">91%</span></div></article>
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">AP</div><div><h3 class="team-card__name">Amara Patel</h3><p class="team-card__role">Marketing Manager</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Marketing</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--neutral">Offline</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:85%;"></div></div><span class="text-sm font-semibold">85%</span></div></article>
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">RC</div><div><h3 class="team-card__name">Ryan Cooper</h3><p class="team-card__role">Sales Director</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Sales</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--success">Online</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:92%;"></div></div><span class="text-sm font-semibold">92%</span></div></article>
          <article class="team-card"><div class="team-card__header"><div class="team-card__avatar" aria-hidden="true">EN</div><div><h3 class="team-card__name">Elena Novak</h3><p class="team-card__role">Backend Engineer</p></div></div><div class="team-card__details"><div><span class="team-card__detail-label">Department</span><span class="team-card__detail-value">Engineering</span></div><div><span class="team-card__detail-label">Availability</span><span class="badge badge--info">Onboarding</span></div></div><div class="team-card__performance"><span class="text-xs text-muted">Performance</span><div class="team-card__performance-bar"><div class="team-card__performance-fill" style="width:78%;"></div></div><span class="text-sm font-semibold">78%</span></div></article>
        </div>""",
    },
    "files": {
        "file": "files.html",
        "title": "Files — InsightBoard",
        "description": "File storage and workspace documents on InsightBoard.",
        "breadcrumb": "Files",
        "content": page_hero("Files & Storage", "Manage workspace files, folders, and storage allocation.")
        + """
        <div class="two-col-grid">
          <section class="two-col-grid__main"><article class="card storage-card"><div class="storage-card__overview"><div class="storage-card__ring" role="img" aria-label="68 percent storage used"><div class="storage-card__ring-inner"><span class="storage-card__ring-value">68%</span><span class="storage-card__ring-label">Used</span></div></div><div class="storage-card__info"><p class="storage-card__total">68.4 GB <span class="text-muted text-base font-normal">of 100 GB</span></p><p class="storage-card__remaining">31.6 GB remaining</p></div></div>
            <div class="storage-folders"><div class="storage-folder"><div class="storage-folder__header"><span>Documents</span><span>24.2 GB</span></div><div class="storage-folder__bar"><div class="storage-folder__fill" style="width:35%;background-color:var(--chart-1);"></div></div></div><div class="storage-folder"><div class="storage-folder__header"><span>Media</span><span>18.8 GB</span></div><div class="storage-folder__bar"><div class="storage-folder__fill" style="width:27%;background-color:var(--chart-2);"></div></div></div><div class="storage-folder"><div class="storage-folder__header"><span>Backups</span><span>15.1 GB</span></div><div class="storage-folder__bar"><div class="storage-folder__fill" style="width:22%;background-color:var(--chart-3);"></div></div></div></div>
          </article></section>
          <section class="two-col-grid__aside"><div class="table-wrapper table-card"><table class="data-table"><caption class="sr-only">Recent files</caption><thead><tr><th scope="col">Name</th><th scope="col">Size</th><th scope="col">Modified</th></tr></thead><tbody>
            <tr><td>Q2-Report.pdf</td><td>4.2 MB</td><td>Jul 8</td></tr><tr><td>brand-assets.zip</td><td>128 MB</td><td>Jul 7</td></tr><tr><td>api-docs.md</td><td>84 KB</td><td>Jul 6</td></tr><tr><td>team-photo.jpg</td><td>2.1 MB</td><td>Jul 5</td></tr><tr><td>backup-2026.sql</td><td>890 MB</td><td>Jul 4</td></tr>
          </tbody></table></div></section>
        </div>""",
    },
    "settings": {
        "file": "settings.html",
        "title": "Settings — InsightBoard",
        "description": "Workspace and account settings on InsightBoard.",
        "breadcrumb": "Settings",
        "content": page_hero("Settings", "Manage your workspace preferences, account details, and appearance.")
        + """
        <div class="two-col-grid">
          <section class="two-col-grid__main">
            <article class="card"><div class="card__header"><div><h3 class="card__title">Workspace</h3><p class="card__subtitle">General workspace configuration</p></div></div>
              <div style="display:flex;flex-direction:column;gap:var(--space-4);">
                <div><label for="ws-name" class="text-sm font-medium">Workspace Name</label><input type="text" id="ws-name" class="topnav__search-input" style="margin-block-start:var(--space-2);max-width:100%;" value="NovaScale"></div>
                <div><label for="ws-plan" class="text-sm font-medium">Plan</label><input type="text" id="ws-plan" class="topnav__search-input" style="margin-block-start:var(--space-2);max-width:100%;" value="Enterprise" readonly></div>
              </div>
            </article>
            <article class="card" style="margin-block-start:var(--space-4);"><div class="card__header"><div><h3 class="card__title">Notifications</h3><p class="card__subtitle">Email and push preferences</p></div></div>
              <ul class="task-list"><li class="task-item"><label class="task-checkbox"><input type="checkbox" checked><span class="task-checkbox__box" aria-hidden="true"></span></label><div class="task-item__content"><p class="task-item__title">Weekly summary emails</p></div></li><li class="task-item"><label class="task-checkbox"><input type="checkbox" checked><span class="task-checkbox__box" aria-hidden="true"></span></label><div class="task-item__content"><p class="task-item__title">Invoice payment alerts</p></div></li><li class="task-item"><label class="task-checkbox"><input type="checkbox"><span class="task-checkbox__box" aria-hidden="true"></span></label><div class="task-item__content"><p class="task-item__title">Marketing updates</p></div></li></ul>
            </article>
          </section>
          <section class="two-col-grid__aside">
            <article class="card"><div class="card__header"><div><h3 class="card__title">Appearance</h3><p class="card__subtitle">Color theme preference</p></div></div>
              <p class="text-sm text-muted" style="margin-block-end:var(--space-4);">Use the theme switcher in the top navigation bar, or match your system preference automatically.</p>
              <div class="theme-switch" role="radiogroup" aria-label="Color theme" style="display:flex;width:fit-content;">
                <label for="theme-light" class="theme-switch__btn"><span class="icon icon--sun" style="--icon-size: 16px" aria-hidden="true"></span><span>Light</span></label>
                <label for="theme-dark" class="theme-switch__btn"><span class="icon icon--moon" style="--icon-size: 16px" aria-hidden="true"></span><span>Dark</span></label>
              </div>
            </article>
          </section>
        </div>""",
    },
    "help": {
        "file": "help.html",
        "title": "Help — InsightBoard",
        "description": "Help center and documentation for InsightBoard.",
        "breadcrumb": "Help",
        "content": page_hero("Help Center", "Find answers to common questions and learn how to use InsightBoard.")
        + """
        <div class="charts-grid">
          <article class="card charts-grid__item--half"><h3 class="card__title">Getting Started</h3><p class="card__subtitle" style="margin-block:var(--space-3) 0;">Learn the basics of navigating your dashboard, reading metrics, and managing your workspace.</p></article>
          <article class="card charts-grid__item--half"><h3 class="card__title">Reports &amp; Export</h3><p class="card__subtitle" style="margin-block:var(--space-3) 0;">Generate PDF and CSV reports, schedule automated exports, and share with stakeholders.</p></article>
          <article class="card charts-grid__item--half"><h3 class="card__title">Team Management</h3><p class="card__subtitle" style="margin-block:var(--space-3) 0;">Invite members, assign roles, and configure department-level permissions.</p></article>
          <article class="card charts-grid__item--half"><h3 class="card__title">Billing &amp; Invoices</h3><p class="card__subtitle" style="margin-block:var(--space-3) 0;">Understand your plan, view invoices, and update payment methods.</p></article>
        </div>
        <section style="margin-block-start:var(--space-8);" aria-labelledby="faq"><header class="section-header"><h2 class="section-header__title" id="faq">Frequently Asked Questions</h2></header>
          <article class="card"><details style="padding:var(--space-4) 0;border-block-end:var(--border);"><summary class="font-semibold text-sm" style="cursor:pointer;">How do I switch between light and dark mode?</summary><p class="text-sm text-muted" style="margin-block-start:var(--space-3);">Click the sun or moon icons in the top navigation bar. By default, InsightBoard follows your operating system's color scheme preference.</p></details>
          <details style="padding:var(--space-4) 0;border-block-end:var(--border);"><summary class="font-semibold text-sm" style="cursor:pointer;">Can I export my data?</summary><p class="text-sm text-muted" style="margin-block-start:var(--space-3);">Yes. Use the Export Data button on the dashboard or visit the Reports page to download CSV and PDF exports.</p></details>
          <details style="padding:var(--space-4) 0;"><summary class="font-semibold text-sm" style="cursor:pointer;">How do I invite team members?</summary><p class="text-sm text-muted" style="margin-block-start:var(--space-3);">Navigate to the Team page and click Invite Member, or use the Invite Team button on the dashboard overview.</p></details></article>
        </section>""",
    },
}


def patch_index_shell():
    """Minimal index.html shell updates (theme inputs, meta)."""
    index_path = ROOT / "index.html"
    text = index_path.read_text(encoding="utf-8")

    if 'name="color-scheme"' not in text:
        text = text.replace(
            '<meta name="theme-color"',
            '<meta name="color-scheme" content="light dark">\n  <meta name="theme-color"',
        )

    if 'id="theme-light"' not in text:
        text = text.replace(
            "<body>\n  <div class=\"app\">",
            '<body>\n  <input type="radio" name="theme" id="theme-light" class="theme-switch__input" value="light">\n  <input type="radio" name="theme" id="theme-dark" class="theme-switch__input" value="dark">\n\n  <div class="app">',
        )

    index_path.write_text(text, encoding="utf-8")
    print("Patched index.html shell")


def main():
    patch_index_shell()

    for key, page in PAGES.items():
        html = render_shell(
            title=page["title"],
            description=page["description"],
            canonical=f"{BASE_URL}/{page['file']}",
            breadcrumb=page["breadcrumb"],
            active=key,
            content=page["content"],
        )
        out = ROOT / page["file"]
        out.write_text(html, encoding="utf-8")
        print(f"Generated {page['file']}")

    # Update sitemap
    sitemap = ROOT / "sitemap.xml"
    urls = ['  <url>\n    <loc>https://insightboard.roboticela.com/</loc>\n    <lastmod>2026-07-08</lastmod>\n    <priority>1.0</priority>\n  </url>']
    for page in PAGES.values():
        urls.append(
            f'  <url>\n    <loc>https://insightboard.roboticela.com/{page["file"]}</loc>\n    <lastmod>2026-07-08</lastmod>\n    <priority>0.8</priority>\n  </url>'
        )
    sitemap.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    print("Updated sitemap.xml")

    # Ensure icon masks applied to index.html
    from migrate_icons import migrate_file
    if migrate_file(ROOT / "index.html"):
        print("Migrated index.html icons")


if __name__ == "__main__":
    main()
