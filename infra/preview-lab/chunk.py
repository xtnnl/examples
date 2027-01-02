from pathlib import Path
from small import start
state = Path('release.txt')

def show(path):
    mode = state.read_text().strip() if state.is_file() else 'a'
    if mode not in ('a', 'b', 'both'):
        return 503, 'unknown release'
    current = 'a' if mode == 'a' else 'b'
    if path == '/desk':
        return 200, '''<!doctype html><meta charset="utf-8"><title>Release</title>
<h1>Page VERSION</h1>
<button id="pick">Details</button><p id="result">waiting</p>
<script>
document.getElementById('pick').onclick = async () => {
  const box = document.getElementById('result')
  try { box.textContent = (await import('/details-VERSION.js')).default }
  catch { box.textContent = 'load failed' }
}
</script>'''.replace('VERSION',current), 'text/html'
    for version in ('a','b'):
        if path == '/details-'+version+'.js' and (mode=='both' or version==mode):
            return 200, 'export default "details '+version+'"', 'text/javascript'
    return 404, 'missing'

start(19564, show, parallel=True)
