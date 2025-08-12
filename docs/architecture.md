# CacheOptimizer Architecture Overview

## System Context
CacheOptimizer is an asynchronous analytics and diagnostics platform for distributed build environments. It complements Gradle, Bazel, and Soong build systems by observing their performance through build scan data.

---

## High-Level Components
1. **Event Ingestion Engine (`src/event_processor.py`):** Efficiently streams multi-gigabyte build scan JSON files.
2. **Analysis Engine (`src/analyzer.py`):** Identifies patterns, hotspots, and trends across build events.
3. **Verification Layer (`src/validator.py` / `src/poison_detector.py`):** Checks for environmental hermeticity and cross-agent consistency.
4. **Reporting Interface (`src/reporter.py`):** Transforms metrics into human-readable Markdown, HTML, and Rich visual summaries.

---

## Data Flow
```mermaid
graph LR
    BS[Build Scans] -- JSON --> EP[Event Processor]
    EP -- BuildEvent Stream --> AN[Analyzer]
    EP -- Fingerprints --> PD[Poison Detector]
    AN -- CacheReport --> RP[Reporter]
    PD -- PoisonEvent List --> RP
    RP -- Markdown/JSON --> AR[Actionable Results]
```

---

## Technical Features
- **Stateless Analysis:** Can be run on-demand or as a CI post-step without a persistent database.
- **Pluggable Rule System:** Rule logic for classifying miss reasons is externalized in `config/rules.yaml`.
- **Low-Memory Footprint:** Uses Python generators to process millions of task events without holding them in RAM.
- **Hermetic Validation:** Checks for local machine drift that could cause non-reproducible cache outcomes.
