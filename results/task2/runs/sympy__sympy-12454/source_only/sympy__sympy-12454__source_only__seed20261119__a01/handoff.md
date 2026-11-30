The issue is in the `is_upper` property in `sympy/matrices/matrices.py` at line 1072. The current implementation:

```python
return all(self[i, j].is_zero
           for i in range(1, self.rows)
           for j in range(i))
```

This tries to access indices like (3,2) for a 4x2 matrix, causing IndexError because column index 2 is out of bounds. The fix is to limit the column range to the actual number of columns:

```python
return all(self[i, j].is_zero
           for i in range(1, self.rows)
           for j in range(min(i, self.cols)))
```

This ensures that we never try to access a column 