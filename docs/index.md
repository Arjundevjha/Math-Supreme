# Math-Supreme

Pure-Python library of mathematical operations across Algebra, Calculus,
Discrete Math, Geometry, Linear Algebra, Numerical Methods, Probability and
Statistics, Information Theory, and Applied Math — implemented without using
Python's standard `math` module.

## Installation (Editable Development)

```bash
pip install -e ".[dev]"
```

## Documentation Preview

```bash
pip install -e ".[docs]"
mkdocs serve
```

## Verification

```bash
python scripts/check_no_stdlib_math.py
pytest
```
