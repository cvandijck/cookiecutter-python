"""Turn the generated folder into a git repository, and optionally push its first commit.

The repository is needed from the start: setuptools-scm reads the version from git, and
`make install` installs the pre-commit hooks into it.
"""

import shutil
import subprocess
import sys

INITIALIZE_REPO = '{{ cookiecutter.initialize_repo }}' == 'True'
DEFAULT_BRANCH_NAME = 'main'
REPO_URL = '{{ cookiecutter.url }}.git'


def run_git(*args: str) -> None:
    subprocess.run(['git', *args], capture_output=True, check=True)


def main() -> None:
    if shutil.which('git') is None:
        if INITIALIZE_REPO:
            sys.exit('error: git is not installed, so the repository cannot be initialized')
        print('warning: git is not installed; run `git init` before `make install`')
        return

    run_git('init', '--initial-branch', DEFAULT_BRANCH_NAME)

    if INITIALIZE_REPO:
        run_git('add', '.')
        run_git('commit', '-m', 'chore: generate the project from cookiecutter-python')
        run_git('remote', 'add', 'origin', REPO_URL)
        run_git('push', '-u', 'origin', DEFAULT_BRANCH_NAME)


if __name__ == '__main__':
    main()
