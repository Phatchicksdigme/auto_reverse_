---
name: jsrpc-universal
description: 'JsRpc "kill-all" (Remote Procedure Call / RPC) technique — expose the JS or native algorithm functions inside an already-loaded real page/App via WebSocket/HTTP RPC, so Python can remotely invoke the algorithm in its real environment, eliminating the need to extract code, mock the environment, or reimplement the algorithm in pure code. Covers browser targets (Tampermonkey/console injection of HlClient → regAction registration → /go /execjs invocation) and Android targets (Java/native methods hooked and registered via SekiroClient inside frida/Xposed). Two mainstream frameworks: jxhczhl/JsRpc (a.k.a. "Heilianguai", a Go WebSocket server + JsEnv_Dev.js browser client, the de facto standard) and yint-tech/sekiro-open (production-grade distributed RPC, supporting web/Android/frida/Xposed, group+clientId routing, load balancing, cross-language). Also provides a decision guide: when to use JsRpc vs pure-algo vs node environment mocking. Trigger keywords: jsrpc, kill-all, rpc remote invocation, HlClient, regAction, JsEnv_Dev, execjs, Heilianguai, sekiro, SekiroClient, registerAction, registerSekiroHandler, remote invocation without extracting code, turn the browser into an RPC client, frida rpc, expose the algorithm, group clientId, ws://127.0.0.1:12080. languages: [zh, en]'
---

# jsrpc-universal

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/jsrpc-universal/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/jsrpc-universal/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `jsrpc-universal`.
