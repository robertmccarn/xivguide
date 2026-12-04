# XIV Guide

Minimal static-site starter for deployment on Cloudflare Pages. Application content is intentionally not included yet.

## Cloudflare Pages

Create a Pages project and connect this GitHub repository.

- **Production branch:** `main`
- **Framework preset:** None
- **Build command:** Leave empty
- **Build output directory:** `/` (repository root)
- **Root directory:** `/`

Cloudflare Pages serves `index.html` directly. No build step is required.

## Local preview

Serve the repository root with any static file server:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.
