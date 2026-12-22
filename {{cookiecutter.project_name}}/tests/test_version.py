"""`__version__` comes from the setuptools-scm file, with a fallback when it is missing."""

import subprocess
import sys

import {{ cookiecutter.package_name }}
from {{ cookiecutter.package_name }}._version import __version__

# Blocks `_version` before importing the package, as when the file was never generated.
IMPORT_WITHOUT_VERSION_FILE = """
import sys
sys.modules['{{ cookiecutter.package_name }}._version'] = None
import {{ cookiecutter.package_name }}
print({{ cookiecutter.package_name }}.__version__)
"""


def test_version_comes_from_version_file():
    assert {{ cookiecutter.package_name }}.__version__ == __version__


def test_version_falls_back_without_version_file():
    result = subprocess.run(
        [sys.executable, '-c', IMPORT_WITHOUT_VERSION_FILE],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == '0.0.0+unknown'
