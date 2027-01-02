from pathlib import Path
from small import start
import sqlite3

def lesson():
    conn=sqlite3.connect(':memory:', isolation_level=None)
    conn.execute('create table tray(id integer primary key, done integer)')
    conn.executemany('insert into tray values(?,0)',[(1,),(2,),(3,)])
    return conn

active=lesson()
last='first'
def route(path):
    global active,last
    if path!='/tray':
        return 404,'missing'
    tag=Path('class.txt').read_text().strip()
    if tag not in ('first','second'):
        return 503,'unknown class'
    if tag!=last:
        active.close()
        active=lesson()
        last=tag
    if tag=='first' and Path('practice.flag').exists():
        active.execute('update tray set done=1 where id=2')
    rows=active.execute('select id from tray where done=0 order by id')
    return 200,tag+' open=' + ','.join(str(row[0]) for row in rows)
try:
    start(19570,route)
finally:
    active.close()
