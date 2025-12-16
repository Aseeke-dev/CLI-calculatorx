
# CLI Calculator

A small command-line calculator that runs on Windows via `calc.bat` or directly with Python.

**Features:**
- Basic arithmetic: `add`, `sub`, `mult`, `div`
- Additional ops: `avg`, `root`, `logarithm`, `power`

**Requirements:**
- Python 3.8 or newer installed and available on your PATH.

**Files:**
- [calc.bat](calc.bat): Windows wrapper that forwards arguments to `calc.py`.
- [calc.py](calc.py): The calculator implementation.

**Usage (Windows)**
- Run via the batch wrapper (recommended):

```powershell
.\calc.bat add 2 3 4
```

- Or run directly with Python:

```powershell
python calc.py mult 5 6
```

**Commands and examples**
- `add <n1> <n2> [<n3> ...]` — sum numbers
	- Example: `calc.bat add 1 2 3` → Result: 6
- `sub <n1> <n2> [<n3> ...]` — subtract sequentially
	- Example: `calc.bat sub 10 3 2` → Result: 5
- `mult <n1> <n2> [<n3> ...]` — multiply numbers
	- Example: `calc.bat mult 4 5` → Result: 20
- `div <n1> <n2> [<n3> ...]` — divide sequentially
	- Example: `calc.bat div 20 5` → Result: 4
- `avg <n1> <n2> [<n3> ...]` — average
- `root <x> [n]` — n-th root (default n=2)
- `logarithm <x> [base]` — logarithm (default base=10)
- `power <x> <y>` — x to the power y

Notes:
- All numeric arguments are parsed as floats. Non-numeric arguments will produce an error message.
- Most commands require at least two numeric arguments; `root` and `power` accept command-specific arity.