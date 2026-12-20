from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_9b5a6b():
    raw = [" foxtrot ", "echo\n", "  ", "alpha"]
    assert process_data(raw) == ["foxtrot", "echo", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
