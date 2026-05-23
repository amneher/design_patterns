"""Singleton pattern example in Python."""


class SingletonExample:
    """Minimal starter implementation for the Singleton pattern."""

    def describe(self) -> str:
        return "singleton (creational) in Python"


def main() -> None:
    example = SingletonExample()
    print(example.describe())


if __name__ == "__main__":
    main()
