# copilot-development-e2e-20261128
Disposable Copilot autonomous-development end-to-end fixture; no production code

## Duration formatting

`duration.format_duration(seconds)` formats a nonnegative integer number of
seconds as `H:MM:SS`. Hours are unbounded; minutes and seconds use two digits.

```python
from duration import format_duration

format_duration(0)       # "0:00:00"
format_duration(59)      # "0:00:59"
format_duration(3661)    # "1:01:01"
format_duration(360000)  # "100:00:00"
```

Negative integers raise `ValueError`. Other types, including `bool`, `float`
and `str`, raise `TypeError`; nothing is coerced.

Run the tests with:

```
python3 -m unittest discover -s tests -v
```
