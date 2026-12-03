<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MasonicTombomb/annunciator/main/docs/_static/logo/annunciator-lockup-dark.svg">
    <img alt="annunciator" src="https://raw.githubusercontent.com/MasonicTombomb/annunciator/main/docs/_static/logo/annunciator-lockup.svg" width="380">
  </picture>
</h1>

Error, warning and information handling and logging for Python.

`annunciator` uses only the Python standard library. It gives you:

- structured log records with seven severity levels and context data,
- message catalogues: each message has a code, a cause and a remedy,
- coded exceptions and coded warnings,
- decorators and context managers for error handling (`handle_errors`,
  `guard`, `retry`, `ErrorCollector`, `timed`, `log_calls`, `deprecated`),
- hooks that record exceptions that no code caught,
- plain text, colour and JSON Lines output, with file rotation,
- redaction of secret data, a duplicate filter and a rate limit,
- reports, CSV export and a command-line interface for log files,
- a Sphinx directive that writes your message reference,
- for long runs: a flight recorder, `once`/`every`/`throttle`, progress
  records, stall detection and failure fingerprints,
- for evidence: run manifests, tamper-evident log files (`annunciator
  verify`) and run comparison (`annunciator diff`),
- for robust operation: one log writer for many processes, local variables
  in tracebacks and soft checks,
- for development: `annunciator lint`, a pytest fixture and an HTML report.

## Install

Into any Python environment (venv, conda, mamba, pyenv, system):

```console
python -m pip install annunciator
```

From GitHub (latest `main`, or a fixed tag):

```console
python -m pip install "git+https://github.com/MasonicTombomb/annunciator.git"
python -m pip install "git+https://github.com/MasonicTombomb/annunciator.git@v1.1.7"
```

With conda or mamba, from the channel `MasonicTombomb` on anaconda.org:

```console
conda install -c MasonicTombomb annunciator
mamba install -c MasonicTombomb annunciator
```

To make a new environment with it: `conda create -n myenv -c MasonicTombomb
annunciator`. The package is `noarch`: one package for all platforms. In a
conda environment, `pip install` as above also works.

With uv: `uv pip install annunciator`.

From a local clone: `python -m pip install .`

Python 3.9 or later is necessary. On Python 3.9 and 3.10, install the extra
`toml` to read TOML files: `python -m pip install "annunciator[toml]"`.

## Command-line interface

The command `annunciator` (or `python -m annunciator`) works with log files
in JSON Lines format and with message catalogues:

| Command | What it does |
| --- | --- |
| `report PATH` | Summary of a log: counts by severity and code, distinct failures. `--html FILE` writes an HTML report. |
| `view PATH` | Shows the events. `--csv FILE` writes them to a CSV file. |
| `diff FIRST SECOND` | Compares two runs. Exit status 1 if the second run has new problems. |
| `verify PATH` | Examines a tamper-evident log (`file_chain`). Exit status 1 if the chain is broken. |
| `lint PATHS` | Examines the message codes in Python source code, and calls of `once`, `every` and `throttle` that need `key=`. |
| `catalogue`, `explain CODE` | Shows the message definitions. |
| `check-config PATH` | Examines a TOML or JSON configuration file. |
| `demo` | Shows an example of each severity. |

`report` and `view` select events with `--min-severity`, `--code`,
`--logger`, `--text` and `--fingerprint`. The exit status of `report` is 0,
1 (errors) or 2 (critical errors), so a script can stop after a bad run.
The commands read only UTF-8 files (exit status 65 for other files). The
manual gives all options and exit statuses.

## Release

1. Set `__version__` in `src/annunciator/_version.py` and add an entry to
   `CHANGELOG.md`.
2. Commit, then tag and push: `git tag v1.2.0 && git push origin main v1.2.0`.
   The workflow starts only for a tag that starts with a lowercase `v`.

The workflow `.github/workflows/release.yml` builds the sdist and wheel,
runs the tests and the doctests on the wheel on Linux, Windows and macOS
(Python 3.9 and 3.13), publishes to PyPI only if they pass, creates a GitHub
release with the files attached and builds a conda package. The workflow
uploads the conda package to anaconda.org only if the repository secret
`ANACONDA_API_TOKEN` is set. Make the token on anaconda.org (Settings,
Access) with the permission to upload. A new token is necessary when the
old one expires or anaconda.org revokes it.

## Quick start

```python
from annunciator import MessageCatalogue, CodedError, configure, get_logger

configure(level="INFO", file="logs/run.jsonl", file_format="json")
log = get_logger(__name__)

APP = MessageCatalogue("APP", "Application messages")
APP.define(1, "E", "The detector '{name}' does not answer.",
           cause="The detector has no power or the cable is not connected.",
           remedy="Make sure that the detector has power. Examine the cable.")

log.info("The measurement started.", sample="CeO2-04", live_time=600)
log.event("APP-E-0001", name="HPGe-2")
raise CodedError(code="APP-E-0001", name="HPGe-2")
```

## Development

```console
python -m pip install -e ".[docs,test]"
python -m pytest
python -m pytest --doctest-modules src/annunciator
python -m annunciator lint src
```

The release workflow runs the same tests and doctests on the built wheel.

If PyCharm or another IDE cannot find the modules of the editable install,
add `--config-settings editable_mode=compat` to the `pip install` command.

## Documentation

The built user manual (document ANN-UM-001, Issue 8, for version 1.1.7) is
in the directory `manual` (PDF and HTML). Its source files are in the
directory `docs`. Its structure follows ISO/IEC/IEEE 26514:2022. Its text
follows the writing rules of ASD-STE100 Issue 9.

```console
python -m pip install ".[docs]"
sphinx-build -b html docs docs/_build/html
sphinx-build -M latexpdf docs docs/_build
python tools/ste_check.py docs
```

## Logo and colours

The logo is an annunciator panel: a bezel with six alarm windows, one lit.
Its source is `docs/_static/latex/annunciatorlogo.sty`; the PDF manual draws
it from that file, and `python tools/make_logo.py` makes the SVG files in
`docs/_static/logo` (needs `latex` and `dvisvgm`).

| Colour | Hex | Use |
| --- | --- | --- |
| Panel slate | `#1E2A33` | bezel, title band, headings, table headers |
| Lamp amber | `#F5A800` | the lit window, rules, accents |
| Amber (text) | `#8F5B00` | links on light backgrounds |
| Alarm red | `#C8102E` | cautions, errors |
| Normal green | `#2E7D4F` | tips, correct results |
| Advisory blue | `#2F6FA3` | notes |
| Steel | `#5B6B78` | secondary text |
| Lens | `#ECE7DA` | labels, text on slate |

Headings use Roboto Condensed Bold.

## Licence

MIT. Refer to the file `LICENSE`.
