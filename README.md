# softmax-stability

Convert finite logits to probabilities using max subtraction to reduce overflow risk.

## Python API

```python
from softmax_stability import solve
probabilities = solve(logits)
```

Pass a nonempty sequence of finite numeric logits. The returned list has the same length, contains nonnegative probabilities, and sums to approximately one.

```python
from softmax_stability import solve
print(solve([0, 0]))  # [0.5, 0.5]
```

The function normalizes one vector; it does not apply an axis or batch dimension.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
