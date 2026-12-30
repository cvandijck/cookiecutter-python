# cookiecutter-python

A [cookiecutter](https://github.com/cookiecutter/cookiecutter) template for Python projects: a `src/` package managed with uv, checked with Ruff, ty and pytest, released from git tags, and set up for working with coding agents.

## Getting started

```console
uv tool install cookiecutter
cookiecutter https://github.com/cvandijck/cookiecutter-python
cd <project_name>
make install
make test
```

Cookiecutter asks for the project details:

| Option | What it sets |
| --- | --- |
| `project_name` | The folder and title. The package name (`package_name`) and the distribution and Docker names (hyphenated) follow from it. |
| `minimal_python_version` | `requires-python`, Ruff's target, the CI version and the Docker base image. The weekly workflow tests every newer version up to 3.14. |
| `github_owner`, `url` | The repository the badges, project URLs and changelog links point at. |
| `license` | Apache-2.0 (the default), which also adds a `NOTICE` file with the credit others pass on; BSD-3-Clause; or a restricted use-by-permission license. |
| `publish_to_pypi` | Adds a PyPI trusted-publishing job to the release workflow. |
| `publish_docker_image` | Pushes the Docker image to GitHub's registry and Docker Hub on every release, and to Docker Hub as `:main`, for staging. |
| `dockerhub_owner` | The Docker Hub account the image goes to. Only used with `publish_docker_image`. |
| `staging_image` | When `:main` is built: on every merge to `main`, or once a night when `main` changed. Every merge suits a public repository, where Actions minutes are free; nightly saves minutes on a private one. Only used with `publish_docker_image`. |
| `initialize_repo` | Commits the generated project and pushes it to `url`. The project is always made a git repository, because setuptools-scm reads the version from it. |

## What you get

- **Package**: `src/<package>/` with a console entry point (`__main__.py`), logging setup, exit-code errors and a data folder; the version comes from git tags through setuptools-scm.
- **Tooling**: uv with a lock file, a Makefile (`make help`), and pre-commit hooks for uv-lock, Ruff, ty, gitleaks and file checks.
- **Tests**: pytest with xdist, a `slow` marker that `make test` skips, and tests for the version, the entry points, the console script and logging.
- **CI** (GitHub Actions): `checks` on pull requests and `main` (pre-commit, tests, wheel build); a weekly run on newer Python versions; a Docker image build when its files change, and weekly (on every merge or nightly when it is published); Dependabot updates for Actions, `uv.lock` and the Docker base image in one weekly PR.
- **Releases**: a **Tag release** workflow you run from the Actions tab, and a **Release** workflow that refuses a tag without its CHANGELOG section, runs the full checks, builds once and publishes a GitHub release with the changelog section as notes (and to PyPI and the Docker registries, when chosen). See `docs/releasing.md` in the generated project.
- **Docker**: a uv-based image built from `uv.lock`, running the console script as an unprivileged user.
- **Agent and team workflow**: `AGENTS.md` (issues, branch names, Conventional Commits, pull requests, merging instead of rebasing), `CODING_STANDARDS.md`, `GLOSSARY.md`, `docs/adr/`, `docs/agents/`, and the Claude Code skills of the [`way-of-working`](https://github.com/cvandijck/agent-skills) plugin, which `.claude/settings.json` turns on: `plan` (plan a new app or a large part of one, from idea to issues), `next` (pick the session's work), `wrap-up` (record what a session settled) and `auto-review` (review a pull request against the standards and its issue, and for a refactor it calls for).

## After generating

The agent workflow uses the `way-of-working` plugin, and grills you on smaller plans and issues with the `grilling` and `domain-modeling` skills of the [`mattpocock-skills`](https://github.com/mattpocock/skills) plugin, which it brings along. Install them once per computer, for all projects:

```console
claude plugin marketplace add cvandijck/agent-skills
claude plugin install way-of-working@cvandijck
```

For cloud sessions, turn on `way-of-working`, `general` and `mattpocock-skills` in your claude.ai account instead. [Install](https://github.com/cvandijck/agent-skills#install) says how, and what to do when the install warns that `mattpocock-skills` is missing.

Set up the GitHub repository once, as "One-time setup on GitHub" in the generated `docs/releasing.md` lists: a ruleset that requires the `checks` status on `main`, the issue labels, and, with `publish_to_pypi`, the PyPI trusted publisher and its `pypi` environment. With `publish_docker_image`, also follow "One-time setup on Docker Hub" there: a repository, a token and two GitHub secrets.

## Developing the template

The **Run cookiecutter** workflow generates projects with the default options, with PyPI publishing on and with Docker image publishing on (staging image on every merge, and nightly), then installs, checks, tests and builds each one, and builds and runs its Docker image. To try a change locally:

```console
cookiecutter . --no-input -o ../generated
```
