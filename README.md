# Design Patterns

Homework repository for design pattern implementations.

## Repository Layout

Pattern implementations use this structure:

```text
<category>/<pattern>/<language>/...
```

Example:

```text
behavioral/strategy/python/strategy.py
behavioral/strategy/rust/Cargo.toml
tests/behavioral/test_strategy.py
```

Current categories:

- `behavioral`
- `creational`
- `structural`

Current scaffolded languages:

- `python`
- `rust`

## Templates

Language templates live under `templates/`.

- `templates/python/pattern.py.tmpl`
- `templates/python/test_pattern.py.tmpl`
- `templates/rust/Cargo.toml.tmpl`
- `templates/rust/lib.rs.tmpl`
- `templates/rust/main.rs.tmpl`

## Make Targets

Show all commands:

```bash
make help
```

Create a new pattern (both Python and Rust by default):

```bash
make scaffold-pattern CATEGORY=behavioral PATTERN=observer
```

Create Python only:

```bash
make scaffold-pattern CATEGORY=structural PATTERN=facade LANGUAGES=python
```

Developer lifecycle:

```bash
make format
make lint
make type-check
make test
make build
make check
```

`make check` runs:

1. `make format-check`
2. `make lint`
3. `make type-check`
4. `make test`

## Starter Subset

Starter patterns included in this repo:

- Behavioral: `strategy`
- Creational: `singleton`
- Structural: `adapter`
