import errno
import fcntl
import time

with open('run.lock', 'a') as lock:
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as err:
        if err.errno not in (errno.EACCES, errno.EAGAIN):
            raise
        print('busy')
        raise SystemExit(3)
    print('started', flush=True)
    time.sleep(3)
    print('complete')
