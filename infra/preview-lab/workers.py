from itertools import cycle
from multiprocessing import get_context
from small import start

def worker(end):
    hits = 0
    while end.recv():
        hits += 1
        end.send(hits)

def main():
    context = get_context('spawn')
    workers = []
    for label in ('A','B'):
        parent, child = context.Pipe()
        task = context.Process(target=worker, args=(child,), daemon=True)
        task.start()
        child.close()
        workers.append((label, parent, task))
    turns = cycle(workers)
    total = 0
    def visit(path):
        nonlocal total
        if path != '/hit':
            return 404, 'missing'
        label, pipe, _ = next(turns)
        pipe.send(True)
        value = pipe.recv()
        total += 1
        return 200, f'{label} local={value} total={total}'
    try:
        start(19566, visit)
    finally:
        for _, pipe, task in workers:
            if task.is_alive():
                try:
                    pipe.send(False)
                except OSError:
                    pass
            task.join(2)
            pipe.close()

if __name__ == '__main__':
    main()
