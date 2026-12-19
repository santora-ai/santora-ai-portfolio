import sys
import platform
from pathlib import Path

print("Python version:", sys.version.split()[0])
print("Python location:", sys.executable)
print("Platform:", platform.system(), platform.release())
print("Project folder:", Path(__file__).parent)

in_venv = sys.prefix != sys.base_prefix
print("Virtual environment active:", in_venv)

if in_venv:
    print("OK - you are running inside the project venv.")
else:
    print("NOTE - venv not active yet (activate .venv and run again).")
