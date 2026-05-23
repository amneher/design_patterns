from behavioral.strategy.python.strategy import StrategyExample


def test_describe_contains_pattern_and_language() -> None:
    value = StrategyExample().describe()
    assert "strategy" in value
    assert "Python" in value
