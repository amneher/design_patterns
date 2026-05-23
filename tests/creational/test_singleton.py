from creational.singleton.python.singleton import SingletonExample


def test_describe_contains_pattern_and_language() -> None:
    value = SingletonExample().describe()
    assert "singleton" in value
    assert "Python" in value
