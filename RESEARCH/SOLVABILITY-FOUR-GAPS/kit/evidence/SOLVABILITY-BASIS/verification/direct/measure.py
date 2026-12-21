"""Measure the two commands in fresh child processes on Windows."""
import json
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
results = []
for option, filename in [(['--H'], 'h.json'), ([], 'raw.json')]:
    command = [sys.executable, '-B', '-X', 'utf8', str(base / 'run.py'), *option]
    with (base / filename).open('wb') as stream:
        process = subprocess.Popen(command, stdout=stream)
        status = process.wait()
        import ctypes
        from ctypes import wintypes as wt
        class ProcessMemoryCounters(ctypes.Structure):
            _fields_ = [('cb', wt.DWORD), ('faults', wt.DWORD),
                        ('peak', ctypes.c_size_t), ('other', ctypes.c_size_t * 7)]
        info = ProcessMemoryCounters()
        info.cb = ctypes.sizeof(info)
        handle = wt.HANDLE(int(process._handle))
        assert ctypes.windll.psapi.GetProcessMemoryInfo(handle, ctypes.byref(info), info.cb)
        times = [ctypes.c_uint64() for i in range(4)]
        assert ctypes.windll.kernel32.GetProcessTimes(handle, *(ctypes.byref(t) for t in times))
        cpu = (times[2].value + times[3].value) / 10**7
        record = dict(command=subprocess.list2cmdline(command), stdout=filename, exit=status,
                      cpu_seconds=cpu, peak_working_set_bytes=info.peak)
        print(record)
        results.append(record)
        assert status == 0
        assert cpu < (30 if option else 120) and info.peak < (256 if option else 512)*1024**2
raw = json.loads((base / 'raw.json').read_text())
assert raw['H'] == json.loads((base / 'h.json').read_text())['H']
print(raw['H'][-8:], raw['I'], raw['C'], raw['Cq'])
(base / 'resources.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
