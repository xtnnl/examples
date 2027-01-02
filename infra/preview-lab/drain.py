from pathlib import Path
import time
from small import start

def desk(path):
    if path not in ('/brief','/long'):
        return 404, 'missing'
    if Path('pause.flag').exists():
        return 503, 'paused'
    if path == '/long':
        print('accepted', flush=True)
        time.sleep(4)
        return 200, 'finished'
    return 200, 'ready'

start(19565, desk, parallel=True)
