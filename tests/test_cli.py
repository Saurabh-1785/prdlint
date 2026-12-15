from prdlint.cli import main


def test_main_prints_name_and_returns_zero(capsys):
    assert main() == 0
    assert "prdlint" in capsys.readouterr().out
