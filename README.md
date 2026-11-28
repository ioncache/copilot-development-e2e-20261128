# copilot-development-e2e-20261128
Disposable Copilot autonomous-development end-to-end fixture; no production code

## Duration formatting

```python
from duration import format_duration

format_duration(0)       # "0:00:00"
format_duration(3661)    # "1:01:01"
format_duration(360000)  # "100:00:00"
```

`format_duration(seconds)` returns `H:MM:SS` with unbounded hours. It raises
`ValueError` for negative integers and `TypeError` for non-integers, including
booleans, floats and strings.

Run the tests with:

```
python3 -m unittest discover -s tests -v
```
