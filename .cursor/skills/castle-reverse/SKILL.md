---
name: castle-reverse
description: 'Castle.io (io.castle.android / "Highwind" engine, and the web castle.browser.js) anti-bot reversing — recover how the X-Castle-Request-Token + __cuid (x-castle-client-id) are generated, and reproduce them with an offline generator. Covers the Android native-Java SDK (v3.1.1, fully reversed: hex-assembled device fingerprint + 3-layer nibble-XOR + base64url, NO XXTEA) and the web/JS SDK (v2.6.0 / token v11, via the archived open-source reimpl). Use when a target sends X-Castle-Request-Token / x-castle-client-id, loads castle.browser(.min).js, calls Castle.createRequestToken(), or depends on io.castle.android. Trigger terms: Castle.io, X-Castle-Request-Token, x-castle-client-id, __cuid, io.castle.android, Highwind, castle.browser.js, createRequestToken.'
---

# castle-reverse

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/castle-reverse/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/castle-reverse/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `castle-reverse`.
