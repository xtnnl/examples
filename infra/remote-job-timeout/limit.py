import subprocess
import sys
modes = {
    'fast': "print('done')",
    'fail': "raise SystemExit(6)",
    'slow': "import time; time.sleep(5); print('late')"
}
try:
    result = subprocess.run([sys.executable, '-c', modes[sys.argv[1]]], timeout=1)
except subprocess.TimeoutExpired:
    print('deadline')
    raise SystemExit(124)
print('exit', result.returncode)
raise SystemExit(result.returncode)
