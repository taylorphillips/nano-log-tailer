from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_b379e6():
    raw = [" bravo ", "nord\n", "  ", "quartz"]
    assert process_data(raw) == ["bravo", "nord", "quartz"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
