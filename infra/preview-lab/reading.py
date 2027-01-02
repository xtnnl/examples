import sqlite3
from pathlib import Path
from small import start
Path('route.db').touch(exist_ok=False)
writer = sqlite3.connect('route.db', isolation_level=None)
if writer.execute('pragma journal_mode=wal').fetchone()[0] != 'wal':
    raise SystemExit('WAL unavailable')
writer.execute('create table bus(number integer)')
writer.execute('insert into bus values (12)')
old = sqlite3.connect('route.db', isolation_level=None)
fresh = sqlite3.connect('route.db', isolation_level=None)
def number(conn):
    return str(conn.execute('select number from bus').fetchone()[0])
old.execute('begin')
print('first read',number(old))
writer.execute('update bus set number=17')
print('after write',number(writer),flush=True)
def route(path):
    if path != '/bus':
        return 404,'missing'
    if Path('release.flag').exists() and old.in_transaction:
        old.execute('commit')
    return 200, f'left={number(old)} right={number(fresh)}'
try:
    start(19568,route)
finally:
    for db in (old,fresh,writer):
        db.close()
