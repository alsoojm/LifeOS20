import csv
from pathlib import Path

import pytest

from drivekit.names import is_valid_file_name
from drivekit.mover import MoveError, move_file, undo_batch
from drivekit.skeleton import DEFAULT_AREAS, build_skeleton


@pytest.mark.parametrize("name", [
    "2024-04_Whoop_Monthly-Report.pdf",
    "2024-07-18_Child-Name_School-Consent-Form.pdf",
    "2026_Budget_Plan_v02.xlsx",
    "Jane_CV.pdf",
    "2026-10_Author-Name_Book-Title_يوسف-السباعي.pdf",
])
def test_valid_names(name):
    assert is_valid_file_name(name)


@pytest.mark.parametrize("name", [
    "My File.pdf",
    "2024-13_Report.pdf",
    "2024-04-31_Report_Detail.pdf",
    "report final copy.docx",
    "2024-04__Double-Underscore.pdf",
    "2024-04_Report_Final.pdf",
    "noextension",
])
def test_invalid_names(name):
    assert not is_valid_file_name(name)


def test_move_logs_and_refuses_overwrite(tmp_path):
    src = tmp_path / "a.txt"
    src.write_text("x")
    log = tmp_path / "log.csv"
    dest = tmp_path / "area" / "2026_A_Note.txt"
    move_file(src, dest, batch="b1", log_path=log)
    assert dest.exists() and not src.exists()
    rows = list(csv.DictReader(log.open()))
    assert rows[0]["batch"] == "b1" and rows[0]["destination"] == str(dest)

    other = tmp_path / "b.txt"
    other.write_text("y")
    with pytest.raises(MoveError):
        move_file(other, dest, batch="b1", log_path=log)
    assert other.exists()


def test_undo_batch(tmp_path):
    log = tmp_path / "log.csv"
    files = []
    for n in ("a", "b"):
        p = tmp_path / f"{n}.txt"
        p.write_text(n)
        files.append(p)
    for p in files:
        move_file(p, tmp_path / "moved" / p.name, batch="b2", log_path=log)
    undone = undo_batch("b2", log_path=log)
    assert undone == 2
    assert all(p.exists() for p in files)


def test_build_skeleton_is_idempotent(tmp_path):
    created = build_skeleton(tmp_path)
    assert (tmp_path / "00 Inbox").is_dir()
    assert (tmp_path / "_System" / "Logs").is_dir()
    assert len(created) >= len(DEFAULT_AREAS)
    assert build_skeleton(tmp_path) == []
