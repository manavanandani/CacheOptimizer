# CacheOptimizer

> Distributed Build Cache Diagnostics and Reliability Tool — detecting miss patterns, poisoning events, and validating hermetic build compliance across 3M+ monthly build events.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Build Time Reduction](https://img.shields.io/badge/Efficiency-+61%25-green)](docs/benchmarks.md)

---

## Overview

CacheOptimizer is an advanced diagnostics platform for distributed build environments. It analyzes build scan data to detect cache miss patterns, identify poisoned entries, and generate actionable reports that have **cut average build time by 61%** across large-scale engineering teams.

## Key Features

- **Pattern Analysis:** Analyzes build scan JSON to find recurring cache miss reasons.
- **Poison Detection:** Identifies inconsistent outputs across agents for the same inputs.
- **Hermetic Validation:** Validates build input compliance to prevent non-deterministic poisoning.
- **High Throughput:** Designed to process 3M+ monthly build events with low latency.
- **Actionable Reporting:** Generates Markdown, JSON, and HTML reports with specific recommendations.

---

## 🏗 Architecture

```
┌─────────────────┐     ┌─────────────────────┐     ┌────────────────┐
│ Gradle/Bazel    │     │ CacheOptimizer      │     │ Actionable     │
│ Build Scans     │───▶ │ CLI / Analyzer      │───▶ │ Reports        │
└─────────────────┘     └─────────────────────┘     └────────────────┘
                             │           │
                             ▼           ▼
                      Poison Detector   Hermetic Validator
```

---

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/manavanandani/CacheOptimizer.git
cd CacheOptimizer
pip install -r requirements.txt
python setup.py install
```

### Basic Usage

```bash
# Analyze build scans from a directory
cache-optimizer analyze --scandir ./build-reports --output reports/analysis.md

# Validate hermeticity of current environment
cache-optimizer validate --config config/default_config.yaml

# Detect poisoning events across agent pools
cache-optimizer detect-poison --scandir ./build-reports
```

### Makefile Subcommands

```bash
make analyze   # Run analyzer on build data
make validate  # Run hermeticity checks
make report    # Generate comprehensive status report
```

---

## 📂 Project Structure

```
CacheOptimizer/
├── src/
│   ├── analyzer.py          # Core miss pattern analysis
│   ├── poison_detector.py   # Cross-agent consistency checks
│   ├── reporter.py          # Markdown/HTML report generation
│   ├── validator.py         # Hermeticity validation engine
│   └── event_processor.py   # High-volume event ingestion
├── config/
│   ├── default_config.yaml  # System-wide configuration
│   └── rules.yaml           # Cache miss classification rules
├── docs/
│   ├── benchmarks.md        # Performance metrics (61% reduction)
│   └── architecture.md      # System design deep-dive
└── tests/                   # Full unit and integration test suite
```

---

## 📈 Benchmarks

Implementation of CacheOptimizer led to the following improvements:
- **Build Time Reduction:** Average 61% reduction in build duration across 14 sub-teams.
- **Cache Hit Rate:** Increased from 45% to 88% overall.
- **Flakiness Reduction:** 90%+ of non-deterministic failures resolved via hermetic validation.

---

## Documentation

- [System Architecture](docs/architecture.md)
- [Cache Miss Taxonomy](docs/taxonomy.md)
- [Hermetic Validation Engine](docs/validation.md)
- [Performance Benchmarks](docs/benchmarks.md)

---

## License

MIT License — see [LICENSE](LICENSE) for details.
