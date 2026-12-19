---
name: js-trace-engine
description: Generic dynamic instrumentation / trace engine for heavily-obfuscated anti-bot JavaScript. Takes ANY obfuscated JS, weaves Babel AST probes (function enter/exit, variable assignments, member reads), recursively re-instruments every runtime-generated string (eval / new Function / string setTimeout) so code that only exists after decryption is also traced, runs it bare in a Node harness on top of an env-supplement-proxy environment, and dumps an aggregated execution trace (hot functions, hot variables, dynamic code-gen layers, candidate sign outputs). Ships an L2 anti-detection prelude (clock freeze defeats timing anti-debug; DebuggerStatement stripping; eval/Function toString spoofing). This is the OBSERVATION layer that stacks on top of env-supplement-proxy / node-bridge-build (which make the JS RUN) — it shows HOW the algorithm computes, not just its output. Use when you must understand the internal computation of obfuscated sign/cookie JS, capture runtime-decrypted algorithm code, or produce an execution trace to guide deep deobfuscation. Trigger keywords — js instrumentation, dynamic trace, 插桩, 动态插桩, trace 轨迹, hook eval, recursive eval, 织探针, deobfuscation trace, anti-bot sign trace, JSVMP trace, dump runtime code.
---

# js-trace-engine

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/web/js-trace-engine/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/web/js-trace-engine/`, not from `.cursor/skills/`.

Catalog routing: domain `web`, id `js-trace-engine`.
