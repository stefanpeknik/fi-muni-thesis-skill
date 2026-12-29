"""Run the Theses Checker CLI with tools/ (not the CLI's own folder) on sys.path.

The checker's cmd/ folder holds an empty theses_checker_package placeholder that
would shadow the real package, linked here as tools/theses_checker_package.
"""

import runpy
import sys

sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
