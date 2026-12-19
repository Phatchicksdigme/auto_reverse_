---
name: jni-env-patching
description: 'Methodology for stubbing out the JNI environment when emulating an Android SO with unidbg. When native code calls back into the Java layer via JNI to obtain data (device info, credentials, system properties, etc.) and raises an UnsupportedOperationException or a [JNI] unhandled error, follow the principle of "read the Java layer first, then supply a reasonable value" and implement these callbacks in an AbstractJni subclass. Trigger scenarios: unidbg reports an unhandled JNI method; stubbing DvmClass/DvmObject/AbstractJni callbacks; crashes related to FindClass/GetStaticField/CallObjectMethod; simulating system properties such as SDK_INT/Build/TelephonyManager.'
---

# jni-env-patching

This is a Cursor discovery pointer. **Read and follow the canonical skill
before doing any work:**

`skills/native/jni-env-patching/SKILL.md`

Scripts, references, and helper files live next to that file. Resolve every
relative path from `skills/native/jni-env-patching/`, not from `.cursor/skills/`.

Catalog routing: domain `native`, id `jni-env-patching`.
