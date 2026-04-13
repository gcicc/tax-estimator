# 1099 Tax Estimator

A privacy-first PWA for freelancers and 1099 contractors to estimate quarterly tax payments.

## Features

- **Real-time tax calculation** — See federal, self-employment, and state taxes instantly
- **Privacy-first** — Everything calculated locally; no data sent anywhere
- **No bank connection** — Just enter income and expenses manually
- **Quarterly schedule** — See due dates for Q1–Q4 estimated payments
- **2024 federal brackets** — Accurate to current tax law
- **Self-employment tax** — 92.35% of net * 15.3% (half deductible)
- **State tax support** — All 50 states + DC with configurable rates
- **Offline-ready** — Works without internet via service worker caching

## Tech Stack

- **HTML/CSS/JavaScript** — Zero dependencies, ~50KB
- **Service Worker** — Offline support + asset caching
- **Web App Manifest** — Installable on iOS/Android
- **Design System**:
  - Font: Cormorant Garamond (serif) + Inter (sans-serif)
  - Colors: Dark theme (#0d1117 bg, #c4a882 accent)

## Files

- `index.html` — Complete PWA app with all logic
- `manifest.json` — Web app metadata for installation
- `sw.js` — Service worker for offline support
- `.gitignore` — Standard Node.js + IDE excludes

## Quick Start

1. Clone this repo or open `index.html` in a browser
2. On mobile, tap "Add to Home Screen" (iOS) or "Install app" (Android)
3. Enter your gross income (monthly or annual) and business expenses
4. Select your state or enter a flat tax rate
5. See your estimated quarterly tax payments instantly

## Calculation Details

### Federal Income Tax
Uses 2024 tax brackets:
- 10% up to $11,600
- 12% to $47,150
- 22% to $100,525
- 24% to $191,950
- 32% to $243,725
- 35% to $609,350
- 37% above $609,350

### Self-Employment Tax
`taxable_income * 0.9235 * 0.153` (15.3% on 92.35% of net)

### State Tax
Selectable by state or custom flat rate (0–10%).

### Quarterly Payments
Total annual tax ÷ 4. Due dates:
- Q1: January 15
- Q2: April 15
- Q3: June 15
- Q4: September 15

## Privacy

- **No server** — All calculations happen in your browser
- **No analytics** — No tracking, no cookies beyond localStorage
- **No login** — No accounts, no data collection
- **Local storage only** — Remembers if you've seen the onboarding overlay

## Deployment

### GitHub Pages
1. Create a GitHub repo named `tax-estimator`
2. Push this repo to GitHub
3. In repo settings → Pages → set source to `main` branch
4. Site will be live at `https://yourusername.github.io/tax-estimator/`

### Self-hosted
- Copy all three files to any web server (Apache, Nginx, etc.)
- HTTPS recommended for service worker support
- No backend required

## License

Open source. Free to use, modify, and distribute.

## Author

Built for the 60M US freelancers who need quick, private tax planning.

---

**Questions?** Open an issue or review the [2024 IRS Publication 587](https://www.irs.gov/publications/p587) (Business Use of Your Home).
