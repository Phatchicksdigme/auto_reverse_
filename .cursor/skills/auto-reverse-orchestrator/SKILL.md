---
name: auto-reverse-orchestrator
description: 'Fully automated reverse-engineering orchestrator. Given a target (Android APK/AAB/XAPK, web URL, or Windows PE), it drives the end-to-end workflow — fingerprinting → planning the analysis chain → static analysis → dynamic analysis → native deep-dive → result synthesis → reproduction & verification — and produces a structured report. This is the entry point of the auto_reverse project, responsible for deciding "which skill/tool to invoke and when, and what to do next once results come back." Trigger scenarios: automated reversing, "reverse this app/website," auto-reverse, fully automated analysis, "here''s an APK, run it automatically," "I don''t know where to start."'
---

# auto-reverse-orchestrator

This is a Cursor discovery pointer. **Read and follow the canonical orchestrator
skill before doing any work:**

`brain/SKILL.md`

Playbooks, artifact schemas, and the decision tree live under `brain/`.
Resolve every relative path from `brain/`, not from `.cursor/skills/`.
