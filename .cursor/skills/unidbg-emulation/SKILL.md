---
name: unidbg-emulation
description: 'Guide to emulating Android SO files with Unidbg. Use the JVM-based unidbg framework to locally emulate Android ARM32/ARM64 .so files for reverse engineering, algorithm extraction, signature generation, and reconstructing Java/Native call chains. Covers project structure (unidbg-android/unidbg-api/backend), writing Emulator/DalvikVM/AbstractJni test classes, rootfs configuration, choosing among the Unicorn2/Dynarmic/KVM/Hypervisor backends, and wiring up JNI callbacks (together with jni-env-patching). Trigger scenarios: setting up a unidbg project, running a .so''s JNI methods, extracting cryptographic signatures, emulating SO algorithms.'
---

# unidbg-emulation

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/native/unidbg-emulation/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/native/unidbg-emulation/`, not from `.cursor/skills/`.

Catalog routing: domain `native`, id `unidbg-emulation`.
