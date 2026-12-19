---
name: env-supplement-proxy
description: 'Use an ES6 Proxy recursive wrapper + access logging for "automatic environment supplementation / automatic environment disclosure"—wrap globalThis/window/navigator/document in a recursive Proxy, trap get/set/has/getOwnPropertyDescriptor/deleteProperty, record every "accessed but undefined" path, and pair it with an AI loop (run → catch X is not defined / undefined access → add a stub → rerun → until output stabilizes → diff against a real-browser sample) to semi-automatically supplement the browser environment that anti-scraping/sign obfuscated JS needs when running in headless Node. Covers the core mechanism, the auto-completion loop, and detection/anti-debugging pitfalls (Function.prototype.toString [native code] integrity, toString/valueOf/Symbol.toPrimitive coercion, in/hasOwnProperty, property descriptor getter vs value, navigator/screen/canvas/WebGL/timezone fingerprint consistency, iframe/contentWindow, performance.now/Date timing, UA/platform/webdriver consistency, Proxy leakage via toString/stack), and provides a framework selection table (sdenv / qxVm / NodeSandbox / boda_jsEnv / js-sandbox-env-framework / Browser-Env / node-crawler-env-utils) plus the escape route of upgrading to a real browser. Trigger keywords: environment supplementation, automatic environment supplementation, Proxy environment supplementation, environment disclosure, env completion, window is not defined, navigator is not defined, document is not defined, jsdom, sdenv, browser environment simulation, running encrypted JS headless, proxy hook environment detection, fill whatever is missing, pure-JS environment framework, AI environment supplementation. languages: [zh, en]'
---

# env-supplement-proxy

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/env-supplement-proxy/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/env-supplement-proxy/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `env-supplement-proxy`.
