
from log_analyzer import analyze_logs


def test_analyze_logs(capsys):
    analyze_logs()

    output = capsys.readouterr().out

    assert "Total INFO messages: 6" in output
    assert "Total WARNING messages: 3" in output
    assert "Total ERROR messages: 5" in output


def test_missing_log_file(monkeypatch, capsys):
    monkeypatch.setattr("log_analyzer.LOG_FILE", "logs/missing.log")

    analyze_logs()

    output = capsys.readouterr().out

    assert "Log file not found" in output


def test_empty_log_file(tmp_path, monkeypatch, capsys):
    empty_file = tmp_path / "empty.log"
    empty_file.write_text("")

    monkeypatch.setattr("log_analyzer.LOG_FILE", str(empty_file))

    analyze_logs()

    output = capsys.readouterr().out

    assert "Log file is empty" in output
