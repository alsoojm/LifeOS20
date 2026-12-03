import csv
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


def test_inventory_lists_files(tmp_path):
    (tmp_path / "d").mkdir()
    (tmp_path / "d" / "x.pdf").write_text("x")
    out = tmp_path / "inv.csv"
    r = run(SCRIPTS / "inventory.py", tmp_path / "d", out)
    assert r.returncode == 0, r.stderr
    rows = list(csv.DictReader(out.open()))
    assert rows[0]["name"] == "x.pdf"


def _review(tmp_path, decision):
    src = tmp_path / "old name.pdf"
    src.write_text("x")
    sheet = tmp_path / "review.csv"
    with sheet.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Current Path", "Proposed Name", "Proposed Location", "Decision"])
        w.writerow(["1", str(src), "2026_Doc_Note.pdf", str(tmp_path / "area"), decision])
    return src, sheet


def test_apply_review_dry_run_moves_nothing(tmp_path):
    src, sheet = _review(tmp_path, "Approve")
    r = run(SCRIPTS / "apply_review.py", sheet, "--log", tmp_path / "log.csv", "--dry-run")
    assert r.returncode == 0, r.stderr
    assert src.exists()
    assert "would move" in r.stdout


def test_apply_review_moves_approved_only(tmp_path):
    src, sheet = _review(tmp_path, "Approve")
    r = run(SCRIPTS / "apply_review.py", sheet, "--log", tmp_path / "log.csv")
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "area" / "2026_Doc_Note.pdf").exists()


def test_apply_review_skips_blank_decision(tmp_path):
    src, sheet = _review(tmp_path, "")
    run(SCRIPTS / "apply_review.py", sheet, "--log", tmp_path / "log.csv")
    assert src.exists()
