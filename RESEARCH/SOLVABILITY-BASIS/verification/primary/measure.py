"""Windows process CPU time and peak working set, including this harness."""
import ctypes as ct
import json
from pathlib import Path
import runpy
import sys
import time
from contextlib import redirect_stdout


class ProcessMemory(ct.Structure):
    _fields_ = [("size", ct.c_uint), ("faults", ct.c_uint), ("peak", ct.c_size_t),
                ("remaining", ct.c_size_t*7)]


base = Path(__file__).resolve().parent
records = {}
sys.argv = [str(base / "run.py")]
for mode in ["H", "all"]:
    sys.argv = [str(base / "run.py")] + (["H"] if mode == "H" else [])
    with (base / ("H.json" if mode == "H" else "raw.json")).open("w") as stream:
        with redirect_stdout(stream):
            runpy.run_path(sys.argv[0], run_name="__main__")
    mem = ProcessMemory()
    mem.size = ct.sizeof(mem)
    assert ct.windll.psapi.GetProcessMemoryInfo(ct.c_void_p(-1), ct.byref(mem), mem.size)
    records[mode] = dict(cpu_seconds=time.process_time(), peak_working_set_bytes=mem.peak)
    assert mem.peak <= (256 if mode == "H" else 512)*2**20
    assert time.process_time() <= (30 if mode == "H" else 120)
assert json.loads((base / "H.json").read_text())["H"] == json.loads((base / "raw.json").read_text())["H"]
records["command"] = "python -B -X utf8 measure.py"
records["scope"] = "Windows process cumulative through each stage, H then full run including H."
records["failures"] = []
(base / "measurements.json").write_text(json.dumps(records, indent=2) + "\n")
print(records)
