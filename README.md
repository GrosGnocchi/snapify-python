# 📸 Snapify — Website Screenshot API

> **One API call to capture any website.** PNG, JPEG, WebP. Full-page, mobile, custom CSS.

[![API Status](https://img.shields.io/badge/status-online-brightgreen)](https://snapify.dev)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://pypi.org/project/snapify/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

```bash
curl -H "X-API-Key: your_key" "https://snapify.dev/v1/screenshot?url=https://example.com" -o screenshot.png
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| ⚡ **Blazing Fast** | Sub-second captures with persistent Chromium |
| 📱 **Full-page + Mobile** | Entire pages or specific elements, mobile emulation |
| 🎨 **Custom CSS** | Inject CSS to hide popups or apply branding |
| 🖼️ **Multiple Formats** | PNG, JPEG, WebP with configurable quality |
| 🔒 **API Key Auth** | Secure auth with rate limiting & quota enforcement |
| 💪 **99.9% Uptime** | Production-grade Docker + Caddy infrastructure |

## 🚀 Quickstart

### 1. Get your free API key

```bash
curl "https://snapify.dev/v1/register?email=you@example.com"
# → {"api_key": "snp_...", "plan": "free", "quota": 25}
```

### 2. Take a screenshot

```bash
curl -H "X-API-Key: snp_your_key" \
  "https://snapify.dev/v1/screenshot?url=https://example.com&full_page=true" \
  -o screenshot.png
```

### 3. Check your usage

```bash
curl -H "X-API-Key: snp_your_key" "https://snapify.dev/v1/usage"
# → {"allowed": true, "plan": "free", "used": 1, "remaining": 24, "limit": 25}
```

## 📦 Python Client

```python
from snapify import Snapify

# With existing key
client = Snapify("snp_your_key")

# Or register for a new one
client = Snapify.register("you@example.com")

# Capture a screenshot
client.save("https://example.com", "screenshot.png", full_page=True)

# Capture with mobile viewport
client.save("https://example.com", "mobile.png",
            mobile=True, width=375, height=812)

# Capture as WebP
data = client.screenshot("https://example.com",
                         image_format="webp", quality=85)

# Check usage
print(client.usage())
# → {'allowed': True, 'plan': 'free', 'used': 3, 'remaining': 22}
```

## 📋 API Reference

### `GET /v1/screenshot`

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `url` | string | **required** | URL to capture |
| `full_page` | bool | `false` | Capture entire scrollable page |
| `mobile` | bool | `false` | Emulate mobile viewport |
| `width` | int | `1280` | Viewport width (320-3840) |
| `height` | int | `720` | Viewport height (240-2160) |
| `delay` | int | `0` | Wait before capture (ms, 0-10000) |
| `image_format` | string | `png` | Output: `png`, `jpeg`, or `webp` |
| `quality` | int | `90` | Image quality (10-100) |

### `POST /v1/screenshot`

Same options as JSON body. Supports additional fields:

| Field | Type | Description |
|-------|------|-------------|
| `css_injection` | string | CSS to inject before capture |
| `dark_mode` | bool | Simulate `prefers-color-scheme: dark` |
| `selector` | string | CSS selector to capture specific element |

### `GET /v1/usage`

Returns your current plan usage and remaining quota.

### `GET /v1/register`

`?email=you@example.com` — Get a free API key (25 screenshots/month).

## 💰 Pricing

| Plan | Price | Screenshots | Features |
|------|-------|-------------|----------|
| **Free** | €0 | 25/mo | All formats, basic rate limiting |
| **Starter** | €9/mo | 500/mo | Full-page, mobile, CSS injection, email support |
| **Pro** | €29/mo | 5,000/mo | Everything + priority support, SLA |

## 🔧 Node.js / JavaScript

```javascript
const res = await fetch("https://snapify.dev/v1/screenshot?url=https://example.com", {
  headers: { "X-API-Key": "snp_your_key" }
});
const buffer = Buffer.from(await res.arrayBuffer());
require("fs").writeFileSync("screenshot.png", buffer);
```

## 🐚 Bash / Shell

```bash
#!/bin/bash
API_KEY="snp_your_key"
URL="https://example.com"
curl -s -H "X-API-Key: $API_KEY" \
  "https://snapify.dev/v1/screenshot?url=$URL&full_page=true&image_format=webp" \
  -o "$(echo $URL | sed 's/[^a-zA-Z0-9]//g').webp"
```

## 🏗️ Architecture

```
User → HTTPS → Caddy (TLS) → FastAPI → Playwright (Chromium)
                ↑
          snapify.dev
```

Built with ❤️ using:
- **FastAPI** — Python async web framework
- **Playwright** — Browser automation
- **Caddy** — Auto TLS reverse proxy
- **Docker** — Container orchestration
- **SQLite** — Usage tracking & billing

## 📄 License

MIT — use it freely in your projects.

---

<p align="center">
  <a href="https://snapify.dev">snapify.dev</a> ·
  <a href="mailto:support@snapify.dev">support@snapify.dev</a>
</p>
