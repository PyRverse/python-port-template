# Example API

```python
center(values: Iterable[float]) -> tuple[float, ...]
```

Subtract the arithmetic mean from each input value, preserving order. The input
is materialized once; the function returns a new tuple and does not mutate the
input. Numeric inputs are converted to Python floats.

Empty inputs, NaNs, and positive or negative infinities raise `ValueError`.
An unrepresentable sum or centered result raises `OverflowError`. Nonconvertible
inputs raise the normal `float` conversion error. Missing-value behavior is
explicitly outside this example's scope.

This example is not an R package port. Real methods need their own shape,
dtype, missing-value, categorical, convergence, and error contracts.

## Try the input contract

After [installing the project](../README.md#start-developing), run
[the walkthrough](../examples/input_contract.py) from the repository root:

```sh
python examples/input_contract.py
```

```text
Iterator: (-2.0, -1.0, 3.0)
Constant: (0.0, 0.0, 0.0)
Empty: ValueError (there is no arithmetic mean).
```

The iterator supplies `1`, `2`, and `6` once. Their mean is `3`; subtract it
from each value to get `-2`, `-1`, and `3` in that order. Each constant input
equals its mean, `7`, so its centered values are all zero. The script catches
the documented `ValueError` for the empty input and exits successfully.

`center` is a teaching example. The arithmetic is hand-checkable and is not
evidence of R parity.
