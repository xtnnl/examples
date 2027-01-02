from small import start
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('branch', choices=['west', 'east'])
branch = parser.parse_args().branch
print('branch', branch, flush=True)
start(0, lambda path: (200, branch) if path == '/hall' else (404, 'missing'))
