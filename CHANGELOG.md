# Change record

## 1.1.7 (2026-12-03)

Fixed:

- `check_finite` counts a text, `None` or a different object as a value
  that is not finite. Before, `check_finite(["1.5", 2.0])` ended in
  `RecursionError` and `check_finite([None, 1.0])` raised `TypeError`.
- `annunciator diff` (`compare_runs`): a new code that does not have the
  catalogue format (for example `DB-TIMEOUT`) is not a regression. Before,
  such a code gave a regression and the exit status 1.
- `annunciator report`, `view`, `diff` and `verify`: a file that is not
  UTF-8 text gives one line of text and the exit status 65. Before, the
  command stopped with a traceback.
- `select_events`: `since` and `until` without a time zone are UTC.
  Before, they raised `TypeError`.
- `Run`: a run that `KeyboardInterrupt` (Ctrl+C) stops has the status
  `interrupted`. Before, its status was `completed`.
- `file_chain`: at the start, a last line that is not JSON (for example a
  plain text log) starts a new chain at once. Before, the library read the
  whole file into memory. An incomplete last line is ignored.

Added:

- `annunciator lint` finding `changing-key`: a call of `once`, `every` or
  `throttle` that makes its message text at run time (f-string, `%` or
  `.format`) and gives no `key=`. Such a call does not limit the records
  and uses more memory for each call.
- Tests of the soft checks, the command-line interface, the run status,
  `compare_runs`, `select_events` and the chain start.
- User manual ANN-UM-001, Issue 8.

## 1.1.6 (2026-12-03)

Version 1.1.6 contains all changes of 1.1.5. The release workflow of
1.1.5 stopped before it published, so 1.1.5 is not on PyPI or conda.

Fixed:

- Release workflow: the doctest step installs `docutils` and runs all
  doctests. Before, the step tried to ignore `sphinxext.py`, the ignore
  did not apply in CI and the step stopped on all platforms.
- `file_chain`: at the start, the chain continues from the last complete
  record of the log file. If that record has no chain data, a new chain
  starts. Before, for a log file without chain data, the library read the
  whole file into memory.

Added:

- Test: a log file without chain data at the end starts a new chain.
- User manual ANN-UM-001, Issue 7.

## 1.1.5 (2026-12-03, not released)

Fixed:

- Redaction: the redaction filter now also cleans the context data of a
  coded exception (`with_context(...)`). With `redact_patterns`, it also
  cleans the exception text and the traceback. Before, a
  `CodedError(...).with_context(password=...)` wrote the password to the
  log.
- With `asynchronous=True` and in worker processes, events keep the
  context data of a coded exception. Before, these fields were lost.
- `file_chain`: after a restart, the chain continues correctly when the
  last record of the file is larger than 64 KiB. Before, the chain started
  again at sequence number 1 and `annunciator verify` reported a file that
  nobody changed as failed.
- `once` and `every`: when two threads call at the same time, the logger
  records the message one time. Before, it could record the message no
  times.
- CSV export (`export_csv`, `annunciator view --csv`): a cell that starts
  with `=`, `+`, `-`, `@`, a tab or a carriage return gets `'` before it.
  Thus a spreadsheet does not run log text as a formula.

Changed:

- The release workflow runs the tests and the doctests on the installed
  wheel on all platforms before it publishes.
- Removed the unused internal helper `filters._decision`.

Added:

- Tests of redaction, the log chain, `once` with threads and the CSV
  export.
- User manual ANN-UM-001, Issue 6.

## 1.1.4 (2026-11-20)

Fixed:

- `CodeFilter` accepts a message code that is not text (for example an
  integer). Before, the filter raised `TypeError` in the logging call.
- `Event.from_dict` ignores an `exception` or `source` entry that is not
  a mapping. Before, a malformed event record raised `AttributeError`.
- Type fixes in `events`, `handlers`, `hooks`, `testing`, `formatters` and
  `sphinxext`. The PyCharm inspections give no warnings or errors for
  these modules.

Added:

- Tests of unusual record and event data (`tests/test_robustness.py`).

## 1.1.3 (2026-11-19)

Fixed:

- `annunciator lint` no longer reports `missing-field` for replacement
  fields named like a parameter of a different function (for example
  `operation`, `category` or `key` in `log.event(...)`). The check now uses
  the parameters of the called function: `event`, `warn`, a coded error or
  warning class, or else the parameters of all functions that take `code=`.
  The lint of the annunciator source code now gives no findings.
- `annunciator lint` now examines the fields of `warn(None, ...)` and of
  calls with `message=None`. `None` is not a message text.
- `annunciator lint`: type fixes and removal of an unused variable.

Added:

- Tests of `annunciator lint` (`tests/test_lint.py`) and the optional
  dependency group `test` (`pip install -e .[test]`).
- `sphinx_rtd_theme` in the optional dependency group `docs`.

## 1.1.2 (2026-11-13)

Changed:

- The conda package gets its version from `src/annunciator/_version.py`.
  Release 1.1.1 has no conda package.
- The release workflow uses Node 24 versions of the GitHub actions.

## 1.1.1 (2026-11-13)

Changed:

- The HTML report has the style of a printed industrial report: a title
  block, numbered sections, ruled tables, a fixed-width font and no colour.
  It adds a summary by message code, event numbers, `EXPAND ALL` and `PRINT`.
- User manual ANN-UM-001, Issue 3.

## 1.1.0 (2026-11-12)

Added:

- Flight recorder: the options `flight_recorder`, `flight_level` and
  `flight_trigger`.
- The log methods `once`, `every` and `throttle`, with a summary of rejected
  records (`ANN-I-0320`).
- `Progress`, `track` and `Watchdog` for progress records and stall detection.
- Failure fingerprints in events and in reports.
- `start_run` and `Run`: run manifest, run result and exit status.
- Tamper-evident log files: the option `file_chain`, `verify_chain` and the
  command `annunciator verify`.
- `compare_runs` and the command `annunciator diff`.
- `annunciator.multiprocess`: one log writer for many processes.
- The option `capture_locals`: local variables in tracebacks, with redaction.
- Soft checks: `check`, `check_range`, `check_finite`, `check_type`,
  `check_not_empty`, `check_one_of`.
- `annunciator lint`: static check of message codes in source code.
- `annunciator.testing`: `capture_events` and the pytest fixture
  `annunciator_events`.
- `write_html_report` and the option `--html` of the command `report`.
- The selection option `--fingerprint`.
- User manual ANN-UM-001, Issue 2.

Changed:

- Plain text shows a maximum of 120 characters for each field value.

## 1.0.0 (2026-11-12)

- First release.
