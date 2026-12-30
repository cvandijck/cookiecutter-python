# {{ cookiecutter.project_name }}

<p>
  <a href="{{ cookiecutter.url }}/actions/workflows/test.yaml"><img alt="CI" src="{{ cookiecutter.url }}/actions/workflows/test.yaml/badge.svg?branch=main"></a>
  <a href="{{ cookiecutter.url }}/actions/workflows/weekly.yaml"><img alt="Weekly" src="{{ cookiecutter.url }}/actions/workflows/weekly.yaml/badge.svg?branch=main"></a>
  <img alt="Python {{ cookiecutter.minimal_python_version }}+" src="https://img.shields.io/badge/python-{{ cookiecutter.minimal_python_version }}%2B-blue">
  <img alt="Status: alpha" src="https://img.shields.io/badge/status-alpha-orange">
</p>

{{ cookiecutter.short_description }}

## Installation

{% if cookiecutter.publish_to_pypi -%}
Install {{ cookiecutter.project_name }} from PyPI:

```console
python -m pip install {{ cookiecutter.__project_name_hyphenated }}
```

Or install the wheel from a [GitHub release]({{ cookiecutter.url }}/releases):
{%- else -%}
Install the wheel from a [GitHub release]({{ cookiecutter.url }}/releases):
{%- endif %}

```console
python -m pip install {{ cookiecutter.package_name }}-0.1.0-py3-none-any.whl
```
{%- if cookiecutter.publish_docker_image %}

Or run a release from its Docker image:

```console
docker run --rm {{ cookiecutter.dockerhub_owner.lower() }}/{{ cookiecutter.__project_name_hyphenated }} --help
```
{%- endif %}

## Getting started

*Describe the typical use of {{ cookiecutter.package_name }}, as a library or as a console script.*

Import the library in Python:

```python
import {{ cookiecutter.package_name }}
```

Run the console script:

```console
{{ cookiecutter.package_name }} --help
{{ cookiecutter.package_name }} input.txt output.txt --log-file run.log
```

## Development

You need [uv](https://docs.astral.sh/uv/) and `make`.

```console
make install   # environment, project and pre-commit hooks
make test      # tests without the slow ones; make test-all runs them too, make test-quiet prints less
make pre-commit
make help      # every task
```

- How code is written: [CODING_STANDARDS.md](CODING_STANDARDS.md)
- How issues, branches, commits and pull requests work, for people and agents: [AGENTS.md](AGENTS.md)
- Versions and releases: [docs/releasing.md](docs/releasing.md)
- Domain terms and decisions: [GLOSSARY.md](GLOSSARY.md), [docs/adr/](docs/adr/)

The agent workflow uses the [`way-of-working`](https://github.com/cvandijck/agent-skills) Claude Code plugin. Install it once per computer; it brings the `mattpocock-skills` plugin along:

```console
claude plugin marketplace add cvandijck/agent-skills
claude plugin install way-of-working@cvandijck
```

For cloud sessions, turn on `way-of-working`, `general` and `mattpocock-skills` in your claude.ai account instead. [Install](https://github.com/cvandijck/agent-skills#install) says how, and what to do when the install warns that `mattpocock-skills` is missing.

## License

{% if cookiecutter.license == 'Apache-2.0' %}Copyright {{ cookiecutter.package_release }} {{ cookiecutter.author }}. Apache License 2.0; see [LICENSE](LICENSE). You may use, change and share {{ cookiecutter.project_name }}, also commercially. When you pass it on, or something made from it, include the license and the credit in [NOTICE](NOTICE), and say which files you changed.{% elif cookiecutter.license == 'BSD-3-Clause' %}BSD 3-Clause; see [LICENSE](LICENSE).{% else %}Restricted: use by permission only; see [LICENSE](LICENSE).{% endif %}
