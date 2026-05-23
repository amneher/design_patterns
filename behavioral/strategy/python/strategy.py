"""Strategy pattern example in Python."""


class StrategyExample:
    """Minimal starter implementation for the Strategy pattern."""

    def describe(self) -> str:
        return "strategy (behavioral) in Python"


def main() -> None:
    example = StrategyExample()
    print(example.describe())


if __name__ == "__main__":
    main()
