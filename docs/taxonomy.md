# Cache Miss Taxonomy

CacheOptimizer classifies cache misses into a structured taxonomy to distinguish between expected changes and actionable infrastructure bugs.

## 📁 1. Input Non-Determinism (Actionable)
- **Absolute Paths:** Task inputs contain absolute file paths, which differ across build machines.
- **Dynamic Timestamps:** Build scripts include current system time in task parameters.
- **Environment Variables:** Builds depend on unpinned host environment variables (e.g. $USER, $PWD).
- **Tool Version Drift:** Different agents use different JDK or NDK minor versions for the same task.

## 📁 2. Architectural Limitations (Inertia)
- **Non-Cacheable Annotation:** Tasks marked with `@DisableCachingByDefault` or `@Parallelizable(false)`.
- **Overlapping Task Outputs:** Multiple tasks sharing the same output directory, forcing local execution.
- **No Outputs Declared:** Tasks with no file or directory outputs; caching is automatically skipped.

## 📁 3. Expected Changes (Normal)
- **Source Code Modification:** Developers changing code in the local workspace.
- **Dependency Version Upgrades:** Moving to a newer version of a library.
- **Configuration Overrides:** Passing specific flags to a one-off build.

## 📁 4. Infrastructure Failures (Critical)
- **Network Timeout:** Failed connection to the remote cache HTTP endpoint.
- **Cache Integrity Failure (Poison):** Remote cache contents differ significantly from expected task results.
- **Corrupted Local Storage:** Gradle's local `.gradle` directory is corrupted and falling back to re-execution.
