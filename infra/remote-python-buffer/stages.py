import time
start = time.monotonic()
for n in range(3):
    print(n, round(time.monotonic() - start, 1))
    time.sleep(1)
