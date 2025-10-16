# CLI: three approaches

Simple project showing three ways to build command-line tools in Python:

- `sys_tool.py`: raw script using `sys.argv` (manual parsing)
- `click_tool.py`: command built with `click` (`say --name <NAME>`)
- `fire_expose.py`: exposes `greet` and `goodbye` via `fire`

## Requirements

- Python 3.9+

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Quick tests (run from repo root)

### sys_tool
```bash
python3 src/sys_tool.py # prints: command line
python3 src/sys_tool.py --help # shows usage
python3 -c "import src.sys_tool" # no output
```

### click_tool
```bash
python3 src/click_tool.py --help
python3 src/click_tool.py say --name Alice # Alice
python3 src/click_tool.py say --name peter # Name is not acceptable
```

### fire_expose
```bash
python3 src/fire_expose.py --help
python3 src/fire_expose.py greet Alice # Hello, Alice!
python3 src/fire_expose.py goodbye Bob # Goodbye, Bob.
```
