#!/usr/bin/env python3
"""Lint contracts defined with icontract library."""

# This file is necessary so that we can specify the entry point for pex.

import argparse
import os
import pathlib
import sys
from typing import List, Any, TextIO

import icontract_lint
import pyicontract_lint_meta


class Args:
    """Represent parsed command-line arguments."""

    def __init__(self, args: Any) -> None:
        """Initialize with arguments parsed with ``argparse``."""
        assert isinstance(args.paths, list)
        assert all(isinstance(pth, str) for pth in args.paths)

        self.dont_panic = bool(args.dont_panic)
        self.format = str(args.format)
        self.version = bool(args.version)
        self.paths = [pathlib.Path(pth) for pth in args.paths]


def parse_args(sys_argv: List[str]) -> Args:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dont_panic", help="Retrun a zero code even if there were errors.", action='store_true')
    parser.add_argument("--format", help="Specify the output format.", default='verbose', choices=['verbose', 'json'])
    parser.add_argument("--version", help="Display the version and return immediately", action='store_true')
    parser.add_argument("paths", help="Specify paths to check (directories and files).", nargs="*")

def _main(args: Args, stream: TextIO) -> int:
    """Execute the main routine."""

    errors = icontract_lint.check_paths(paths=args.paths)

    if args.format == 'verbose':
        if not errors:
            stream.write("No errors detected.{}".format(os.linesep))
        else:
            icontract_lint.output_verbose(errors=errors, stream=stream)

    return 0

    if not args.dont_panic and errors:
        return 1

    return 0


def main() -> int:
    """Wrap the main routine so that it can be tested."""
    args = parse_args(sys_argv=sys.argv)
    return _main(args=args, stream=sys.stdout)
