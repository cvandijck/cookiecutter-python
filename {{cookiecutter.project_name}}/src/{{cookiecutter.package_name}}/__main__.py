import argparse
import logging
import sys
from pathlib import Path

from {{ cookiecutter.package_name }} import __version__
from {{ cookiecutter.package_name }}.exceptions import CodedError
from {{ cookiecutter.package_name }}.logging import configure_logging, convert_logging_level

LOGGER = logging.getLogger('{{ cookiecutter.package_name }}')


def run(input_file: Path, output_file: Path) -> None:
    LOGGER.info(f'Running {{ cookiecutter.package_name }} {__version__}')
    LOGGER.info(f'Reading {input_file}, writing {output_file}')
    # ADD YOUR CODE HERE
    LOGGER.info('Done')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='{{ cookiecutter.package_name }}',
        description='{{ cookiecutter.short_description }}',
    )
    parser.add_argument('input_file', type=Path, help='File to read')
    parser.add_argument('output_file', type=Path, help='File to write the result to')
    parser.add_argument('--log-file', type=Path, help='Also write the log to this file')
    parser.add_argument('--log-level', default='INFO', help='DEBUG, INFO, WARNING or ERROR')
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    return parser


def main() -> None:
    args = build_parser().parse_args()
    configure_logging(level=convert_logging_level(args.log_level), log_file_path=args.log_file)

    try:
        run(input_file=args.input_file, output_file=args.output_file)
    except CodedError as error:
        LOGGER.error(error)
        sys.exit(error.exit_code)


if __name__ == '__main__':
    main()
