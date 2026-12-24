"""Build configuration for elidia-agent-cli.

The four bare data trees (``locales/``, ``skills/``, ``optional-skills/``,
``optional-mcps/``) have no ``__init__.py``, so they are invisible to
``packages.find`` and to ``package-data``. They still have to ship in the wheel
and be findable at runtime.

They are copied into the ``elidia_cli/_data`` package directory at build time
and installed with the rest of site-packages -- NOT declared as ``data_files``.
setuptools installs ``data_files`` into ``sysconfig.get_path("data")``, i.e. the
interpreter *prefix*, not site-packages. On a system interpreter
(``/usr/local``, ``C:\\Python311``) that prefix is root/admin-owned, so a plain
``pip install`` wrote the package code first and then died on
``<prefix>/locales/af.yaml`` with ``Errno 13`` -- leaving a half-installed
distribution that needed manual cleanup. Keeping the trees inside the package
means a wheel install writes only to the install scheme's purelib and scripts
directories.

Runtime resolution lives in ``elidia_constants._get_packaged_data_dir`` and
``agent/i18n.py::_locales_dir``; both look for
``<site-packages>/elidia_cli/_data/<name>`` first and then fall back to the old
``<prefix>/<name>`` locations so wheels <= 3.0.1 keep resolving their trees.

The sdist side is grafted in MANIFEST.in, so building a wheel from an sdist
copies from the unpacked sdist root exactly as it does from this repo.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py as _build_py


REPO_ROOT = Path(__file__).parent.resolve()

# Every bare data tree that must end up in the wheel.
DATA_DIRS = (
    "locales",
    "skills",
    "optional-skills",
    "optional-mcps",
)

# Where they land inside the installed distribution: a plain directory inside
# the elidia_cli package (no __init__.py -- it is data, not an importable
# module), so it is covered by the install scheme's purelib.
DATA_PACKAGE = Path("elidia_cli") / "_data"

# Byte-cache and OS cruft must never reach the wheel. MANIFEST.in's
# ``global-exclude`` lines do not apply to files copied this way, so filter here.
EXCLUDE_PATTERNS = ("__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db")


class build_py(_build_py):
    """Stage the bare data trees inside the package before the wheel is laid out.

    ``install_lib`` copies the whole ``build_lib`` tree into site-packages, so
    anything staged here ships with the wheel and installs without needing
    write access to the interpreter prefix.
    """

    def run(self) -> None:
        super().run()
        for name in DATA_DIRS:
            source = REPO_ROOT / name
            if not source.is_dir():
                raise RuntimeError(
                    f"bundled data directory {source} is missing -- refusing to "
                    "build a wheel that would ship without it (see setup.py)"
                )
            destination = Path(self.build_lib) / DATA_PACKAGE / name
            if destination.exists():
                shutil.rmtree(destination)
            shutil.copytree(
                source,
                destination,
                ignore=shutil.ignore_patterns(*EXCLUDE_PATTERNS),
            )
            self.announce(f"staged {name}/ into {destination}", level=2)


setup(cmdclass={"build_py": build_py})
