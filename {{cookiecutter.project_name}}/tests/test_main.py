import subprocess
import sys
from pathlib import Path

import pytest

from {{ cookiecutter.package_name }} import __version__


def run_console(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, '-m', '{{ cookiecutter.package_name }}', *args],
        capture_output=True,
        text=True,
    )


@pytest.mark.console
def test_help_exits_cleanly():
    result = run_console('--help')
    assert result.returncode == 0, result.stderr


@pytest.mark.console
def test_version_prints_the_package_version():
    result = run_console('--version')
    assert result.returncode == 0, result.stderr
    assert __version__ in result.stdout


@pytest.mark.console
def test_missing_arguments_exit_with_usage_error():
    result = run_console()
    assert result.returncode == 2, result.stderr


@pytest.mark.console
def test_run_writes_its_log_file(tmp_path: Path):
    log_file = tmp_path / 'run.log'
    result = run_console('input.txt', 'output.txt', '--log-file', str(log_file))
    assert result.returncode == 0, result.stderr
    assert f'Running {{ cookiecutter.package_name }} {__version__}' in log_file.read_text()
