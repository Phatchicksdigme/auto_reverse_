---
name: capa-triage
description: Use capa (Mandiant) + FLOSS to perform capability triage and string deobfuscation on native libraries (.so / ELF) and executables—before diving into IDA/Ghidra decompilation, automatically identify what capabilities a binary has (crypto/network/anti-debug/anti-analysis/file operations) and recover obfuscated/encoded/stack-built strings (URLs, keys, C2). Trigger scenarios — capa, floss, analyze .so capabilities, identify crypto algorithms, native library capability overview, deobfuscate strings, triage before digging deep.
---

# capa-triage

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/native/capa-triage/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/native/capa-triage/`, not from `.cursor/skills/`.

Catalog routing: domain `native`, id `capa-triage`.
