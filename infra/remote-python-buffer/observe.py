import sys
import time
start = time.monotonic()
for line in sys.stdin:
    print(line.strip(), 'received', round(time.monotonic()-start, 1), flush=True)
