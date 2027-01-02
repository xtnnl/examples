from small import start
from uuid import uuid4

def report(path):
    if path not in ('/line/1','/line/2'):
        return 404, 'missing'
    rid = uuid4().hex
    code, label, step = (200, 'open', 'desk') if path == '/line/1' else (503, 'paused', 'printer')
    print(f'id={rid} step={step} status={code}', flush=True)
    return code, f'{label} id={rid}'

start(19562, report)
