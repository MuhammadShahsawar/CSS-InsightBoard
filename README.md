<p align="center">
  <img src="assets/logo/insightboard-logo.svg" alt="InsightBoard Logo" width="64" height="64">
</p>

<h1 align="center">InsightBoard</h1>

<p align="center">
  <strong>A premium static analytics dashboard built entirely with HTML5 and CSS3</strong>
</p>

<p align="center">
  <a href="https://insightboard.roboticela.com">Live Demo</a> ·
  <a href="#features">Features</a> ·
  <a href="#deployment">Deployment</a> ·
  <a href="LICENSE">License</a>
</p>

<p align="center">
  <img src="assets/illustrations/banner.svg" alt="InsightBoard — Premium Analytics Dashboard" width="800">
</p>

---

## Theme (Light / Dark)

InsightBoard supports **light** and **dark** modes using pure CSS:

- **System default** — Follows your OS `prefers-color-scheme` when no manual choice is made
- **Manual toggle** — Sun/Moon switcher in the top navigation (tablet+) or sidebar (mobile)
- **No JavaScript** — Uses hidden radio inputs and CSS custom properties

> Note: Theme choice resets when navigating to a new page (CSS-only limitation). Use your OS dark mode for a consistent experience across pages.

---

## Pages

| Page | URL | Description |
|------|-----|-------------|
| Dashboard | `index.html` | Full overview with all sections |
| Analytics | `analytics.html` | Performance metrics and traffic charts |
| Customers | `customers.html` | Customer directory |
| Projects | `projects.html` | Project cards and progress |
| Invoices | `invoices.html` | Billing and invoices |
| Reports | `reports.html` | Report library and exports |
| Calendar | `calendar.html` | Monthly calendar and events |
| Messages | `messages.html` | Team conversations |
| Notifications | `notifications.html` | Alerts and updates |
| Team | `team.html` | Team member cards |
| Files | `files.html` | Storage and file list |
| Settings | `settings.html` | Workspace preferences |
| Help | `help.html` | FAQ and documentation |

Regenerate secondary pages after editing the shell: `python scripts/build_pages.py`

---

## Description

**InsightBoard** is a fictional SaaS analytics platform where businesses monitor revenue, customers, projects, team activity, sales, performance, and reports. This project is a **premium static dashboard UI** — not a functional admin panel — designed to demonstrate exceptional HTML and CSS craftsmanship suitable for a professional frontend portfolio and résumé.

The interface draws inspiration from the design quality of companies like Linear, Vercel, GitHub, and Stripe — without copying any existing product. Beauty comes from **layout, spacing, typography, borders, and hierarchy** — never from gradients, shadows, or visual effects.

**Live site:** [https://insightboard.roboticela.com](https://insightboard.roboticela.com)

---

## Features

- **Multi-page site** — 13 pages with shared navigation shell (Dashboard, Analytics, Customers, Projects, and more)
- **Light & dark mode** — CSS-only theme switcher with system preference support (`prefers-color-scheme`)
- **12 KPI statistic cards** with trend indicators and handcrafted SVG icons
- **CSS-only charts** — Bar, line, donut, progress rings, activity heatmap, horizontal bars
- **Data tables** — Orders, invoices, transactions with status badges and pagination
- **Project cards** with progress bars, deadlines, and team avatars
- **Pure CSS checkboxes** for interactive task lists
- **Monthly calendar** with events and current-day highlight
- **Team member cards** with availability and performance metrics
- **Storage usage** with circular progress and folder breakdown
- **Notifications & activity timeline** for workspace events
- **Fully responsive** — 360px to 4K with logical breakpoints
- **WCAG 2.2 AA** — Semantic HTML, ARIA labels, focus states, heading hierarchy
- **SEO optimized** — Meta tags, Open Graph, Twitter Cards, JSON-LD, sitemap, robots.txt
- **CSS micro-interactions** — Button scale, card translate, row highlight, progress animations
- **Modular CSS architecture** — Variables, utilities, layout, components, animations

---

## Folder Structure

```text
InsightBoard/
│
├── index.html
├── analytics.html
├── customers.html
├── projects.html
├── invoices.html
├── reports.html
├── calendar.html
├── messages.html
├── notifications.html
├── team.html
├── files.html
├── settings.html
├── help.html
├── robots.txt
├── sitemap.xml
├── site.webmanifest
├── LICENSE
├── README.md
│
├── css/
│   ├── reset.css
│   ├── variables.css
│   ├── utilities.css
│   ├── layout.css
│   ├── components.css
│   ├── theme.css
│   ├── animations.css
│   └── style.css
│
├── assets/
│   ├── icons/
│   ├── logo/
│   ├── illustrations/
│   ├── favicon/
│   └── images/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
└── docs/
```

---

## Screenshots

> Deploy the project and add screenshots to `assets/images/` for your portfolio.

| Overview | Statistics | Charts |
|----------|------------|--------|
| _Coming soon_ | _Coming soon_ | _Coming soon_ |

---

## Lighthouse Goals

| Category | Target |
|----------|--------|
| Performance | 95+ |
| Accessibility | 100 |
| Best Practices | 100 |
| SEO | 100 |

**Tips for achieving targets:**
- Serve via GitHub Pages or any static CDN
- Enable gzip/brotli compression on your host
- Preconnect to Google Fonts in production if needed
- No render-blocking JavaScript — there is none

---

## Accessibility

- Semantic landmarks: `header`, `aside`, `main`, `nav`, `section`, `article`, `footer`
- ARIA labels on navigation, search, charts, and interactive controls
- Visible `:focus-visible` outlines on all focusable elements
- Screen-reader-only captions on data tables
- `prefers-reduced-motion` respected for all animations
- Color contrast meets WCAG AA across the palette
- Logical heading hierarchy (h1 → h2 → h3)

---

## Browser Support

| Browser | Version |
|---------|---------|
| Chrome | Last 2 |
| Firefox | Last 2 |
| Safari | Last 2 |
| Edge | Last 2 |

Uses modern CSS: Grid, Flexbox, `clamp()`, `aspect-ratio`, container queries, logical properties, and CSS custom properties.

---

## Deployment

### GitHub Pages (Recommended)

1. Push this repository to GitHub
2. Go to **Settings → Pages**
3. Under **Build and deployment**, select **GitHub Actions** as the source
4. The included workflow (`.github/workflows/deploy.yml`) deploys automatically on push to `main`

### Custom Domain

1. In GitHub Pages settings, set custom domain to `insightboard.roboticela.com`
2. Add a `CNAME` record pointing to `<username>.github.io`
3. Enable **Enforce HTTPS**

### Manual Deployment

Upload all files to any static host (Netlify, Vercel, Cloudflare Pages, S3, etc.). No build step required.

```bash
# Clone and open locally
git clone https://github.com/your-username/CSS-InsightBoard.git
cd CSS-InsightBoard

# Serve with any static server (optional)
npx serve .
```

---

## SEO Features

- `<title>` and meta description optimized for search
- Canonical URL: `https://insightboard.roboticela.com/`
- Open Graph and Twitter Card meta tags
- JSON-LD Organization schema
- `robots.txt` with sitemap reference
- `sitemap.xml` for crawlers
- Web app manifest (`site.webmanifest`)
- SVG favicon with theme color `#111827`

---

## Keywords

`analytics dashboard`, `HTML5`, `CSS3`, `static UI`, `SaaS dashboard`, `data visualization`, `portfolio project`, `frontend`, `design system`, `accessibility`, `responsive design`, `CSS charts`, `InsightBoard`, `Roboticela`

---

## Roadmap

- [ ] Persist theme preference across pages (requires optional JS or server-side)
- [ ] Dark mode variant (CSS-only with `prefers-color-scheme` or toggle via checkbox hack)
- [ ] Additional dashboard pages (Analytics detail, Customer profile)
- [ ] Print stylesheet for reports
- [ ] High-resolution screenshot gallery
- [ ] Additional chart types (stacked area, funnel)

---

## Contributing

Contributions are welcome! Please open an issue or pull request with a clear description of your changes. Follow the existing code style:

- No JavaScript
- No gradients, shadows, or glow effects
- Use the spacing scale and design tokens
- Comment major CSS sections
- Maintain WCAG AA accessibility

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Made with precision by <a href="https://roboticela.com">Roboticela</a>
</p>

<p align="center">
  <a href="https://insightboard.roboticela.com">insightboard.roboticela.com</a>
</p>
