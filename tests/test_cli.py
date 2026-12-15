from prdlint.cli import main


def test_main_prints_headings(tmp_path, capsys):
    prd = tmp_path / "prd.md"
    prd.write_text("# Title\n## Problem\n", encoding="utf-8")
    assert main([str(prd)]) == 0
    out = capsys.readouterr().out
    assert "1: # Title" in out
    assert "2: ## Problem" in out


def test_main_returns_2_for_missing_file(tmp_path, capsys):
    assert main([str(tmp_path / "nope.md")]) == 2
    assert "not found" in capsys.readouterr().err
