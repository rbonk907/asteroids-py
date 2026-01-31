# Asteroids-Py 

*A Boot.dev Asteroids clone written in Python (with modifications)*

## Install

### Prerequisites
- uv
- Python 3.13

It's recommended to run this project in a virtual environment. From the root directory run:
```bash
uv venv
source .venv/bin/activate
```
Once the virtual environment is active, add the pygame dependency:
```bash
uv add pygame==2.6.1
```

Then the game should run by calling:
```bash
uv run main.py
```