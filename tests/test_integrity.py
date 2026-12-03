"""Tests of the tamper-evident log file."""

from annunciator import configure, get_logger, shutdown
from annunciator.integrity import verify_chain


def _write(path, *messages, **fields):
    configure(
        file=str(path), file_format="json", file_chain=True, rotate="none",
        console=False, install_hooks=False,
    )
    try:
        for message in messages:
            get_logger("demo").info(message, **fields)
    finally:
        shutdown()


def test_chain_continues_after_restart_with_large_last_record(tmp_path):
    path = tmp_path / "run.jsonl"
    _write(path, "small")
    _write(path, "large", blob="x" * 200_000)
    _write(path, "after the restart")
    result = verify_chain(path)
    assert result.ok, result.to_text()
    assert result.records == 3


def test_changed_record_fails_the_check(tmp_path):
    path = tmp_path / "run.jsonl"
    _write(path, "first", "second", "third")
    lines = path.read_text(encoding="utf-8").splitlines()
    lines[1] = lines[1].replace("second", "changed")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = verify_chain(path)
    assert not result.ok
    assert result.problems[0] == (2, "the contents were changed")
