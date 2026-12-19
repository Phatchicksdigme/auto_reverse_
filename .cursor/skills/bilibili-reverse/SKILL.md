---
name: bilibili-reverse
description: Bilibili (Bilibili / B-site) Android API reverse-engineering skill — reconstruct Bilibili's APP-API protection and request signing end to end. Covers the APP-API `sign` parameter (appkey + appSecret + MD5 over sorted params, computed inside libbili.so), the `x-bili-ticket` JWT / GenWebTicket HMAC, the OAuth2 `access_key` / `refresh_token` refresh flow, native gRPC capture, native SSL plaintext interception (SSL_write/SSL_read), and the comment API (/x/v2/reply/add). Use when the user mentions bilibili, B-site, Bilibili, BiliDroid, libbili.so, APP-API sign, appkey 1d8b6e7d45233436, x-bili-ticket, access_key / refresh_token refresh, or any reversing of Bilibili Android API requests.
---

# bilibili-reverse

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/android/bilibili-reverse/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/android/bilibili-reverse/`, not from `.cursor/skills/`.

Catalog routing: domain `android`, id `bilibili-reverse`.
