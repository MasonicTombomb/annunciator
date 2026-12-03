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


def test_file_without_chain_data_at_the_end_starts_a_new_chain(tmp_path):
    from annunciator.integrity import GENESIS, _last_link

    path = tmp_path / "run.jsonl"
    _write(path, "chained")
    # Records without chain data after the chain: the reader must stop at
    # the last record and not search the whole file for older chain data.
    with path.open("a", encoding="utf-8") as stream:
        for number in range(2000):
            stream.write('{"message": "plain %d", "pad": "%s"}\n' % (number, "x" * 100))
    assert _last_link(path) == (0, GENESIS)


def test_plain_text_log_starts_a_new_chain_after_one_block(tmp_path, monkeypatch):
    from annunciator.integrity import GENESIS, _last_link

    path = tmp_path / "run.log"
    path.write_text("2026-12-03 10:00:00 INFO The run started.\n" * 20000, encoding="utf-8")
    sizes = []
    real_open = type(path).open

    def counting_open(self, *args, **kwargs):
        stream = real_open(self, *args, **kwargs)
        real_read = stream.read
        stream.read = lambda size=-1: sizes.append(size) or real_read(size)
        return stream

    monkeypatch.setattr(type(path), "open", counting_open)
    assert _last_link(path) == (0, GENESIS)
    assert sizes == [65536]


def test_incomplete_last_line_is_ignored(tmp_path):
    from annunciator.integrity import _last_link

    path = tmp_path / "run.jsonl"
    _write(path, "chained")
    with path.open("a", encoding="utf-8") as stream:
        stream.write('{"message": "a write that st')
    assert _last_link(path)[0] == 1
