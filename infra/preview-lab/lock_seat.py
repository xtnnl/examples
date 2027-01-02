from pathlib import Path
import sqlite3
import sys
from small import start

def read(db):
    return str(db.execute('select value from counter').fetchone()[0])

mode = sys.argv[1:]
if mode==['hold']:
    Path('test-lock.db').touch(exist_ok=False)
    owner = sqlite3.connect('test-lock.db', isolation_level=None)
    owner.execute('create table counter(value integer)')
    owner.execute('insert into counter values(8)')
    owner.execute('begin immediate')
    owner.execute('update counter set value=9')
    print('pending',read(owner),flush=True)
    try:
        start(19569,lambda path:(200,'inside='+read(owner)) if path=='/inside' else (404,'missing'))
    finally:
        owner.rollback()
        owner.close()
elif mode in (['add'],['read'],['show']):
    db = sqlite3.connect('file:test-lock.db?mode=rw',uri=True,timeout=.25,isolation_level=None)
    try:
        if mode==['add']:
            db.execute('begin immediate')
            db.execute('update counter set value=value+1')
            db.commit()
        print('committed',read(db),flush=True)
        if mode==['show']:
            start(19569,lambda path:(200,'committed='+read(db)) if path=='/value' else (404,'missing'))
    except sqlite3.OperationalError as err:
        if err.sqlite_errorname != 'SQLITE_BUSY':
            raise
        print('SQLITE_BUSY')
        sys.exit(2)
    finally:
        db.close()
else:
    raise SystemExit('hold | read | add | show')
