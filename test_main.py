import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


def test_line_within_gate():
    assert 1 <= len(main.LINE) <= 280
    assert main.LINE == main.LINE.strip()
    assert main.LINE.strip()
    assert "\n" not in main.LINE
    main.LINE.encode("utf-8")


def test_validate_rejects_too_long():
    try:
        main.validate("x" * 281)
    except ValueError:
        return
    raise AssertionError("validate() accepted a 281-character line")


def test_two_runs_are_byte_identical():
    with tempfile.TemporaryDirectory() as tmp:
        first = os.path.join(tmp, "first.txt")
        second = os.path.join(tmp, "second.txt")
        assert subprocess.run(
            [sys.executable, "main.py", first],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            check=True,
        ).returncode == 0
        assert subprocess.run(
            [sys.executable, "main.py", second],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            check=True,
        ).returncode == 0
        with open(first, "rb") as fh:
            first_bytes = fh.read()
        with open(second, "rb") as fh:
            second_bytes = fh.read()
        assert first_bytes == second_bytes
        assert first_bytes == main.LINE.encode("utf-8")
        assert (os.stat(first).st_mode & 0o777) == 0o644


if __name__ == "__main__":
    test_line_within_gate()
    test_validate_rejects_too_long()
    test_two_runs_are_byte_identical()
    print(f"all tests passed; line is {len(main.LINE)} characters")
