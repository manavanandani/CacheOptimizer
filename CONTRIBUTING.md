# Contributing to CacheOptimizer

## Introduction
CacheOptimizer is an open-source diagnostics tool for build reliability engineering. We welcome contributions that improve analysis accuracy, event throughput, or reporting quality.

## Code Standards
- **Python:** Use `python3.11+`.
- **Typing:** Use type hints for all public functions in `src/`.
- **Testing:** New features must have corresponding tests in `tests/`.
- **Documentation:** Update `docs/` for any changes to analysis logic.

## Contribution Workflow
1. Fork the repository and create a feature branch (`feat/your-improvement`).
2. Install development dependencies: `make install`.
3. Add your changes and run existing tests: `make test`.
4. Ensure your changes follow the `config/rules.yaml` classification standards.
5. Submit a pull request against `main`.

## Coding Style
- Follow [PEP 8](https://peps.python.org/pep-0008/) for code formatting.
- Use Conventional Commits for commit messages.
- Prefer Python generators and streaming for anything processing data in `EventProcessor`.

## Questions?
Reach out to the maintainers at `manavanandani304@gmail.com`.
