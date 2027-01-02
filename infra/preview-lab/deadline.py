import argparse
import time
from small import start
p = argparse.ArgumentParser()
p.add_argument('seconds', type=int, choices=range(1,3601), metavar='seconds')
ttl = p.parse_args().seconds
end = time.monotonic() + ttl
def window(path):
    if path != '/stand':
        return 404, 'missing'
    if time.monotonic() >= end:
        return 410, 'closed'
    return 200, 'model 9'
start(19563, window)
