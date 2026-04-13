# Deployment Guide — 1099 Tax Estimator

## To GitHub (Recommended)

### Step 1: Create GitHub Repo
```bash
# On GitHub.com, create a new repo named "tax-estimator"
# Choose: Public, no README/gitignore/license (we have these)
```

### Step 2: Push to GitHub
```bash
cd /c/Users/gcicc/Dropbox/01-Active-Projects/MobileTapper/tax-estimator

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/tax-estimator.git

# Rename branch if needed (GitHub defaults to 'main')
git branch -M main

# Push
git push -u origin main
```

### Step 3: Enable GitHub Pages
1. Go to repo → Settings → Pages
2. Source: Deploy from a branch
3. Branch: main
4. Folder: / (root)
5. Save

Site will be live at: `https://YOUR_USERNAME.github.io/tax-estimator/`

**Auto-deploy:** Any push to `main` triggers GitHub Actions workflow (see `.github/workflows/deploy.yml`)

---

## Local Testing

### Start a local server:
```bash
# Python 3
python -m http.server 8000

# Python 2
python -m SimpleHTTPServer 8000

# Node.js (if installed)
npx http-server
```

Then visit: `http://localhost:8000`

### Test Service Worker:
1. Open DevTools (F12)
2. Go to Application → Service Workers
3. Should see "tax-v1" registered
4. Go offline (DevTools → Network → Offline)
5. Refresh — should still work

### Test PWA Install (Desktop Chrome):
1. Click address bar icon (install prompt)
2. Or: Menu → More Tools → Create Shortcut

### Test PWA Install (Mobile):
- **iOS Safari:** Share → Add to Home Screen
- **Android Chrome:** Menu → Install app

---

## Self-Hosted Deployment

### Apache
```bash
cp -r /c/Users/gcicc/Dropbox/01-Active-Projects/MobileTapper/tax-estimator/* /var/www/html/tax-estimator/
```

### Nginx
```nginx
server {
    listen 443 ssl http2;
    server_name tax-estimator.example.com;
    root /var/www/tax-estimator;
    index index.html;

    # Service Worker caching headers
    location ~* \.(js|css|svg)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # HTML: no cache (for updates)
    location = /index.html {
        expires -1;
        add_header Cache-Control "must-revalidate";
    }

    # Manifest
    location = /manifest.json {
        expires -1;
        add_header Cache-Control "must-revalidate";
    }

    ssl_certificate /etc/letsencrypt/live/tax-estimator.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/tax-estimator.example.com/privkey.pem;
}
```

### Vercel / Netlify
1. Connect GitHub repo to Vercel/Netlify
2. Default settings work (no build step needed)
3. Deploy → live

---

## File Structure

```
tax-estimator/
├── index.html          # Full PWA app (HTML + CSS + JS)
├── manifest.json       # Web app metadata
├── sw.js              # Service worker (offline support)
├── README.md          # Usage guide
├── DEPLOY.md          # This file
├── .gitignore         # Git excludes
└── .github/
    └── workflows/
        └── deploy.yml # Auto-deploy to GitHub Pages
```

---

## Verification Checklist

- [ ] App loads in browser
- [ ] Calculate with sample data: $5,000/month + $1,000/year expenses
- [ ] Expected quarterly: ~$350–$400 each (varies by state)
- [ ] State dropdown works
- [ ] Monthly ↔ Annual toggle works
- [ ] Onboarding overlay shows on first visit
- [ ] "ℹ Info" button shows overlay again
- [ ] App installs as home screen shortcut
- [ ] Service worker caches (DevTools → Application → Cache Storage → tax-v1)
- [ ] Works offline (turn on airplane mode, refresh)

---

## Monitoring (Post-Launch)

### GitHub repo stats:
- Stars / forks / issues → growth signal
- Clone count → adoption

### Analytics (optional, privacy-respecting):
Add Plausible, Fathom, or Goatcounter if desired (does NOT violate privacy goals).

### Bug reports:
Use GitHub Issues. Common patterns:
- State tax rate accuracy
- Federal bracket updates (yearly review needed for 2025+)
- iOS PWA install edge cases

---

## Cost Analysis

- **GitHub Pages**: Free
- **Custom domain**: ~$10/year (optional)
- **Hosting alternative** (Vercel, Netlify): Free tier covers this
- **Total**: $0–10/year

---

## Future Roadmap

- [ ] Estimated quarterly payment reminders (browser notifications)
- [ ] Export tax summary as PDF
- [ ] Multi-state income support (freelancers in multiple states)
- [ ] Deduction category breakdown (office, equipment, etc.)
- [ ] Integration with tax software links (TurboTax, etc.)
- [ ] Annual tax return checklist

---

## Support

- Report bugs: GitHub Issues
- Feature requests: GitHub Discussions (if enabled)
- Questions: README.md covers all core functionality

---

**Deployed:** [Date]
**Last updated:** [Date]
