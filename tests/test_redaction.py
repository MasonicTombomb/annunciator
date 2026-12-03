"""Tests of the redaction of secret data in exceptions."""

import json

import pytest

from annunciator import CodedError, configure, get_logger, shutdown


@pytest.mark.parametrize("asynchronous", [False, True])
def test_exception_data_is_redacted(tmp_path, asynchronous):
    path = tmp_path / "run.jsonl"
    configure(
        file=str(path), file_format="json", console=False, install_hooks=False,
        asynchronous=asynchronous, redact_patterns=("hunter2",),
    )
    try:
        try:
            raise CodedError("Login failed for hunter2.").with_context(
                password="hunter2", sample="S-1"
            )
        except CodedError:
            get_logger("demo").exception("The login failed.")
    finally:
        shutdown()
    text = path.read_text(encoding="utf-8")
    assert "hunter2" not in text
    record = json.loads(text.splitlines()[-1])
    assert record["fields"] == {"password": "[REDACTED]", "sample": "S-1"}
    assert record["exception"]["message"] == "Login failed for [REDACTED]."
