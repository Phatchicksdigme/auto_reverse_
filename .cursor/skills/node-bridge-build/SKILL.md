---
name: node-bridge-build
description: 'Build an "environment-patching" fallback bridge for anti-bot SDKs (e.g. PerimeterX / Akamai / similar vendors) using jsdom + 11 env-patching modules + a Python curl_cffi coordinator, without relying on a real browser. Trigger scenarios: (1) a pure-algorithm generator temporarily breaks because the SDK was upgraded and you need a Plan B firefight; (2) a new-site spike — get something working in 30 minutes, then decide whether a pure-algorithm approach is worth it; (3) high-bar endpoints (such as the iFood feed) where the pure-algorithm score is not good enough; (4) adapting the existing ifood/ template to a new site (Grubhub / Walmart / Doordash, etc.). Trigger keywords: node bridge env patching / jsdom fake browser / PX SDK fallback / SDK upgrade emergency / build a bridge for <site> / env-patching template adaptation.'
---

# node-bridge-build

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/node-bridge-build/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/node-bridge-build/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `node-bridge-build`.
