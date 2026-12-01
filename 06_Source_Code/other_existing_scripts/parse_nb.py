import json, sys

nb_path = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 2000

with open(nb_path, encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    src = ''.join(cell['source'])
    ctype = cell['cell_type']
    out = "=== CELL " + str(i) + " [" + ctype + "] ===\n" + src[:limit] + "\n"
    sys.stdout.buffer.write(out.encode('utf-8', errors='replace'))
    sys.stdout.buffer.write(b"\n")
