---
name: akamai-reverse
description: 'Akamai Bot Manager (BMP / Bot Manager Premier) reverse-engineering skill — an end-to-end methodology from traffic-capture fingerprinting to generating server-accepted sensor_data / akamai-bm-telemetry and obtaining a valid _abck cookie. Covers the roles of the four cookie types _abck / bm_sz / ak_bmsc / sbsd, the sensor_data POST handshake (N requests; `-1-` invalid state vs `~0~` valid state detection), the two diverging routes Web sensor_data and mobile BMP (pipe -1,2,-94 protocol + RSA/AES/HMAC + PoW), the sensor field structure (-100 system info / -115 verify stats / -117 touch / -143 motion, etc.) and generator parameterization (app package name / lang / version / device fingerprint), as well as the reality of Akamai script version drift (pin script version; sensor format changes across versions). The mobile path routes directly to xvertile/akamai-bmp-generator as a usable starting point; the Web path provides methodology (requires per-target work). Trigger terms: Akamai, Akamai Bot Manager, BMP, sensor_data, akamai-bm-telemetry, _abck, bm_sz, ak_bmsc, sbsd, bm-verify, x-acf-sensor-data, /_bm/, akam, "bypass akamai", "akamai anti-scraping", "_abck invalid". languages: [en]'
---

# akamai-reverse

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/akamai-reverse/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/akamai-reverse/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `akamai-reverse`.
