# Hermetic Validation Engine

## Overview
CacheOptimizer's `HermeticValidator` is a pre-build and post-build check that ensures your CI environment is capable of producing a reproducible, cacheable outcome.

---

## 🔍 Validation Checklist
The validator executes the following checks in order:

1. **Tooling Check:**
   - JDK Version (Pinned to exact major/minor).
   - Python 3.11+ (For diagnostics orchestration).
   - Gradle Wrapper Checksums (SHA256).

2. **Configuration Check:**
   - No absolute paths in `gradle.properties`.
   - `build.gradle` contains no non-deterministic timestamp generation.
   - Pinned artifact repositories; only allows downloads from verified domains.

3. **In-Flight Checks:**
   - Detects absolute path leakage into serialised task inputs.
   - Verifies the remote cache endpoint is reachable and responsive (<50ms).

---

## 🚀 Corrective Actions
When the validator flags an issue, it suggests the following remediation paths:

| Error | Remedy |
| :--- | :--- |
| **JDK Mismatch** | Use SDKMAN to pin `java 17.0.x-tem`. |
| **Absolute Paths** | Replace absolute paths with project-relative paths using Gradle `file()`. |
| **Checksum Mismatch** | Re-install the Gradle wrapper via HTTPS only. |
| **Non-Deterministic Inputs** | Review the 'Input fingerprinting' tab in the build scan UI. |

---

## 🛠 CI Integration
Integrate into your CI pipeline using the `--strict` flag to fail before a build begins:
```bash
python3 src/cli.py validate --config config/default_config.yaml --strict
```
This ensures a non-hermetic environment never contaminates the shared build cache.
