---
name: frida-mitm-capture
description: 'Fully automated Android HTTPS capture skill built on Frida + mitmproxy. Injects an SSL bypass script via attach mode (defeating conscrypt / OkHttp CertificatePinner / NetworkSecurityConfig) and forwards traffic to mitmproxy over adb reverse USB forwarding, saving it as JSONL. Use cases: (1) capturing an Android app''s HTTPS traffic; (2) analyzing the API requests triggered by a given action (parameters, signatures, encrypted fields); (3) locating the API when you don''t know which endpoints a feature calls. Trigger terms: traffic capture, Frida MITM, SSL bypass, HTTPS decryption, API reversing, certificate pinning bypass.'
---

# frida-mitm-capture

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/android/frida-mitm-capture/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/android/frida-mitm-capture/`, not from `.cursor/skills/`.

Catalog routing: domain `android`, id `frida-mitm-capture`.
