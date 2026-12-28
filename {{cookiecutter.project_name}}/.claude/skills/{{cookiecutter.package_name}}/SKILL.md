---
name: {{ cookiecutter.package_name }}
description: "{{ cookiecutter.project_name }} architecture: where each concern lives and how the parts depend on each other. USE FOR: adding a module or feature; finding the file that owns a piece of behavior; checking a package boundary."
---

# {{ cookiecutter.project_name }}

{{ cookiecutter.short_description }}

Keep this file in step with the code: a pull request that adds or moves a module that owns a concern updates the table below (see "Docs" in `docs/agents/pull-requests.md`).

## Where things live

All paths are under `src/{{ cookiecutter.package_name }}/` unless noted.

| Concern | File |
|---|---|
| Version, from git tags through setuptools-scm (`_version.py` is generated) | `__init__.py` |
| Console entry point: arguments, logging setup, exit codes (`python -m {{ cookiecutter.package_name }}`) | `__main__.py` |
| Logging: the package's loggers at one level, other libraries at another (`configure_logging`) | `logging.py` |
| Errors that end the console script with an exit code (`CodedError`) | `exceptions.py` |
| Files shipped with the package (`get_resource_path`) | `resources.py`, `data/` |
| Release notes from `CHANGELOG.md`, the release gate | `scripts/changelog_section.py` |

## Package boundaries

<!-- When the package splits into subpackages, say here which may import which, and enforce it with
Ruff's flake8-tidy-imports rules (`banned-api`, `banned-module-level-imports`) in pyproject.toml. -->

## Checks

`make test` runs the suite without slow tests, `make test-quiet` the same with short output, `make test-all` with them, and `make pre-commit` runs Ruff, ty and the file hooks.
