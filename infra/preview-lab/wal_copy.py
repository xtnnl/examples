from small import start
from pathlib import Path
import sqlite3

for name in ['classroom.db', 'copy.db']:
    Path(name).touch(exist_ok=False)
db = sqlite3.connect('classroom.db',isolation_level=None)
if db.execute('pragma journal_mode=wal').fetchone()[0] != 'wal':
    raise SystemExit('WAL unavailable')
db.execute('pragma wal_autocheckpoint=0')
db.execute('create table seats(label text)')
db.execute("insert into seats values ('A1')")
db.execute("pragma wal_checkpoint(truncate)").fetchall()
db.execute("insert into seats values ('A2')")
print('wal bytes', Path('classroom.db-wal').stat().st_size)
copy = sqlite3.connect('copy.db', isolation_level=None)
db.backup(copy)
db.execute("insert into seats values ('A3')")
def read(conn):
    return ' '.join(x[0] for x in conn.execute('select label from seats order by label'))
print('source',read(db),'copy',read(copy),flush=True)
def route(path):
    if path == '/seats':
        return 200,read(copy)
    return 404,'missing'
try:
    start(19567,route)
finally:
    copy.close()
    db.close()
