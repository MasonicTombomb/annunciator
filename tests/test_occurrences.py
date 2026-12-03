"""Tests of the method once with many threads."""

import threading

from annunciator import get_logger, logger as logger_module


class _PausingLock:
    """Lock that stops each thread after its first release.

    Thus two threads both count a call before one of them examines the count.
    """

    def __init__(self, barrier):
        self._lock = threading.Lock()
        self._barrier = barrier
        self._paused = set()

    def __enter__(self):
        self._lock.acquire()

    def __exit__(self, *exc):
        self._lock.release()
        ident = threading.get_ident()
        if ident not in self._paused:
            self._paused.add(ident)
            self._barrier.wait(timeout=5)


def test_once_records_one_time_when_two_threads_call_together(monkeypatch):
    log = get_logger("demo.once")
    monkeypatch.setattr(logger_module, "_OCCURRENCES", {})
    monkeypatch.setattr(
        logger_module, "_OCCURRENCES_LOCK", _PausingLock(threading.Barrier(2))
    )
    results = []
    threads = [
        threading.Thread(
            target=lambda: results.append(log.once("INFO", "x", key="race"))
        )
        for _ in range(2)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sorted(results) == [False, True]
