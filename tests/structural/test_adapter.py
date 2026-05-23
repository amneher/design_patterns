from structural.adapter.python.adapter import AdapterExample


def test_describe_contains_pattern_and_language() -> None:
    value = AdapterExample().describe()
    assert "adapter" in value
    assert "Python" in value
