"""Recompute JSON from stdout and compare to saved data with exact scalar types."""
import json,subprocess,sys
from pathlib import Path

def canon(data):
    return json.dumps(json.loads(data),sort_keys=True,allow_nan=False,separators=(',',':'))

keys=sys.argv[1].split(',')
output=subprocess.check_output([sys.executable,'-B','-X','utf8',*sys.argv[2:]])
for file in keys:
    if canon(output)!=canon(Path(file).read_bytes()):
        raise ValueError('Output disagrees with '+file)
print('Reproduced',' '.join(keys))
