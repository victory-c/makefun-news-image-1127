# SPDX-License-Identifier: MIT
"""Linux development-only sandbox check. Requires passwordless sudo + namespaces.
Uses an immutable archive of HEAD, no network, a fresh chroot, uid 65534,
a read-only /bot, a clean environment, one CPU, 512 MiB and a 60s timeout.
The only writable directory inside the chroot is /output.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent


def main():
    stage = Path(tempfile.mkdtemp(prefix='world-ledger-sandbox-',dir=os.environ['TMPDIR']))
    stage.chmod(0o755)
    bot, jail, out = stage/'snapshot', stage/'jail', stage/'output'
    for directory in (bot,jail,out):
        directory.mkdir()
    archive = subprocess.check_output(['git','archive','HEAD'],cwd=ROOT)
    with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
        bundle.extractall(bot,filter='data')
    for p in bot.rglob('*'):
        p.chmod(0o555 if p.is_dir() else 0o444)
    bot.chmod(0o555)
    out.chmod(0o777)
    for name in ('bot','output','usr','lib','lib64','python'):
        (jail/name).mkdir()
    jail.chmod(0o555)
    python_home = Path(sys.base_prefix).resolve()
    # Python's standalone distribution is relocatable; system Python uses /usr.
    binary = '/python/bin/python3' if (python_home/'bin/python3').exists() else '/usr/bin/python3'
    allowed_cpu = min(os.sched_getaffinity(0))
    script = '''set -eu
mount --make-rprivate /
for name in usr lib lib64; do
  mount --bind "/$name" "$JAIL/$name"
  mount -o remount,bind,ro "$JAIL/$name"
done
mount --bind "$PYHOME" "$JAIL/python"
mount -o remount,bind,ro "$JAIL/python"
mount --bind "$BOT" "$JAIL/bot"
mount -o remount,bind,ro "$JAIL/bot"
mount --bind "$OUT" "$JAIL/output"
ulimit -v 524288
ulimit -u 64
cd /
exec taskset -c "$CPU" chroot --userspec=65534:65534 --groups=65534 "$JAIL" /usr/bin/env -i PATH=/python/bin:/usr/bin MAKEFUN_OUTPUT_DIR=/output LC_ALL=C.UTF-8 /usr/bin/timeout 60 "$PYBIN" -P -s /bot/main.py
'''
    env = dict(os.environ,JAIL=str(jail),PYHOME=str(python_home),BOT=str(bot),
               OUT=str(out),CPU=str(allowed_cpu),PYBIN=binary)
    results = []
    for attempt in range(2):
        start = time.monotonic()
        proc = subprocess.run(['sudo','-n','--preserve-env=JAIL,PYHOME,BOT,OUT,CPU,PYBIN',
                               'unshare','--mount','--net','--pid','--fork',
                               'bash','-c',script],env=env,capture_output=True,text=True,timeout=70)
        if proc.returncode:
            print(proc.stdout+proc.stderr,file=sys.stderr)
            raise SystemExit(proc.returncode)
        data = (out/'entry.png').read_bytes()
        results.append({'run':attempt+1,'exit':proc.returncode,
                        'seconds':round(time.monotonic()-start,3),
                        'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    assert results[0]['sha256'] == results[1]['sha256']
    assert sorted(p.name for p in out.iterdir()) == ['entry.png']
    report = {'snapshot':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'uid':65534,'cwd':'/','network':'isolated namespace','repo':'read-only /bot',
              'environment':'env -i','memory_limit_mib':512,'cpu_count':1,
              'process_limit':64,'wall_timeout_seconds':60,'runs':results,
              'output_directory':str(out),'result':'PASS'}
    (stage/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
