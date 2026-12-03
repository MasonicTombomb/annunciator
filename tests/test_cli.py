"""Tests of the command-line interface."""

from annunciator.cli import main


def test_file_that_is_not_utf8_gives_status_65(tmp_path, capsys):
    path = tmp_path / "run.jsonl"
    path.write_bytes(b'{"severity": "INFO", "message": "caf\xe9"}\n')
    for command in ("report", "view", "verify"):
        assert main([command, str(path)]) == 65
    assert "not UTF-8" in capsys.readouterr().err
