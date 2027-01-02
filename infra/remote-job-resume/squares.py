from pathlib import Path
import json
import sys
state = Path('progress.json')
temp = Path('progress.next')
version = 'squares-6-v1'
record = json.loads(state.read_text()) if state.exists() else [version,0,0]
name, done, total = record
if name != version or type(done) != int or not 0 <= done <= 6:
    raise SystemExit('wrong task')
if total != done*(done+1)*(2*done+1)//6:
    raise SystemExit('wrong sum')
for n in range(done+1, 7):
    total += n*n
    temp.write_text(json.dumps([version,n,total]))
    temp.replace(state)
    print('saved', n, total)
    if n == 3 and '--pause' in sys.argv:
        break
print('sum', total)
