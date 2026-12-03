"""Tests of the run manifest."""

import pytest

from annunciator.provenance import start_run


def test_run_stopped_with_ctrl_c_is_interrupted():
    with pytest.raises(KeyboardInterrupt):
        with start_run("demo", git=False) as run:
            raise KeyboardInterrupt
    assert run.status == "interrupted"


def test_run_that_calls_sys_exit_is_completed():
    with pytest.raises(SystemExit):
        with start_run("demo", git=False) as run:
            raise SystemExit(0)
    assert run.status == "completed"
