import sys
import datetime
from pathlib import Path

print("Python version:   ", sys.version.split()[0])
print("Python location:  ", sys.executable)
print("Inside a venv:    ", sys.prefix != sys.base_prefix)
print("Today's date:     ", datetime.date.today().isoformat())
print("Script folder:    ", Path(__file__).parent)
