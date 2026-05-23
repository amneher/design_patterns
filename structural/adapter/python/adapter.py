"""Adapter pattern example in Python."""


class AdapterExample:
    """Minimal starter implementation for the Adapter pattern."""

    def describe(self) -> str:
        return "adapter (structural) in Python"


def main() -> None:
    example = AdapterExample()
    print(example.describe())


if __name__ == "__main__":
    main()
