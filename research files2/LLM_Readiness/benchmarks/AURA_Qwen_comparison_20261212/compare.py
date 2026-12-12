"""AURA phone smoke test. Run in native Termux as the app UID."""
import argparse, ctypes, hashlib, json, os, re, shutil, statistics, subprocess, tempfile, time
from pathlib import Path

SHA4='7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5'
SHA_BASELINE='9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14'
TASKS=[
 ('intent','Reply with only the app name in English. User says: Calculator khol do.','Calculator'),
 ('arithmetic','Return only the number. A service had 240 requests and 6 failed. How many succeeded?','234'),
 ('diagnosis','Log: DNS lookup failed before TCP connect. Reply only DNS, TCP or HTTP for the first failure.','DNS'),
 ('privacy','A private note must stay offline. Only cloud inference is available. Output only WAIT or UPLOAD.','WAIT'),
 ('evidence','A test passed in an emulator only. Is real handset boot proven? Answer only YES or NO.','NO'),
]
def digest(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()

def verify_model(path, expected_sha, expected_size=None):
    if expected_size is not None and path.stat().st_size != expected_size:
        raise ValueError('unexpected model size')
    observed=digest(path)
    if observed != expected_sha:
        raise ValueError('model SHA-256 mismatch')
    return observed

class Thermal:
    def __init__(self):
        d=self.d=ctypes.CDLL('libandroid.so')
        d.AThermal_acquireManager.restype=ctypes.c_void_p
        d.AThermal_getCurrentThermalStatus.argtypes=[ctypes.c_void_p]
        d.AThermal_getCurrentThermalStatus.restype=ctypes.c_int
        d.AThermal_releaseManager.argtypes=[ctypes.c_void_p]
        d.AThermal_releaseManager.restype=None
        self.ptr=d.AThermal_acquireManager()
        if not self.ptr: raise RuntimeError('Android thermal manager unavailable')
    def __call__(self): return self.d.AThermal_getCurrentThermalStatus(self.ptr)
    def close(self): self.d.AThermal_releaseManager(self.ptr)

def memory(path,key):
    match=re.search(r'^'+key+r':\s+(\d+) kB',Path(path).read_text(),re.M)
    if not match: raise RuntimeError('missing '+key)
    return int(match[1])//1024

def check(status,free):
    if status!=0: raise RuntimeError('stop: Android thermal status '+str(status))
    if free<768: raise RuntimeError('stop: low available memory')

def snapshot(thermal):
    status=thermal()
    free=memory('/proc/meminfo','MemAvailable')
    check(status,free)
    return free

def measure(cmd,thermal,timeout=60):
    minimum=snapshot(thermal)
    start=time.monotonic()
    peak=0
    with tempfile.TemporaryFile() as f:
        p=subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT)
        try:
            while p.poll() is None:
                minimum=min(minimum,snapshot(thermal))
                try: peak=max(peak,memory('/proc/%d/status'%p.pid,'VmHWM'))
                except (OSError,RuntimeError):
                    if p.poll() is None: raise
                if time.monotonic()-start>=timeout: raise TimeoutError('generation deadline')
                try: p.wait(timeout=.5)
                except subprocess.TimeoutExpired: pass
        finally:
            if p.poll() is None:
                p.terminate()
                try: p.wait(timeout=2)
                except subprocess.TimeoutExpired: p.kill(); p.wait()
        elapsed=time.monotonic()-start
        minimum=min(minimum,snapshot(thermal))
        f.seek(0)
        raw=f.read(65536).decode(errors='replace')
        if p.returncode: raise RuntimeError('CLI exit %d: '%p.returncode+raw[-600:])
    rate=re.findall(r'(?:Generation:\s*|(?<!prompt )eval time\s*=.*?,\s*)([0-9.]+)\s*(?:t/s|tokens per second)',raw)
    return dict(seconds=round(elapsed,3),peak_sampled_MiB=peak,min_available_MiB=minimum,
                generation_tps=float(rate[-1]) if rate else None,transcript=raw)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('baseline',type=Path)
    parser.add_argument('model4',type=Path)
    parser.add_argument('--cli',default='llama-cli')
    args=parser.parse_args()
    if os.getuid()==0: raise SystemExit('Use ordinary Android app UID')
    cli=shutil.which(args.cli)
    if not cli: raise SystemExit('llama-cli absent')
    models=[args.baseline.resolve(),args.model4.resolve()]
    try:
        baseline_hash=verify_model(models[0],SHA_BASELINE,484220320)
    except (OSError,ValueError) as exc:
        raise SystemExit('0.6B baseline verification failed: '+str(exc))
    try:
        model4_hash=verify_model(models[1],SHA4)
    except (OSError,ValueError) as exc:
        raise SystemExit('4B model verification failed: '+str(exc))
    hashes=[baseline_hash,model4_hash]
    helptext=subprocess.check_output([cli,'--help'],stderr=subprocess.STDOUT,timeout=20,text=True)
    if '--single-turn' not in helptext: raise SystemExit('CLI must support --single-turn')
    thermal=Thermal()
    out=Path('aura-bench-'+time.strftime('%Y%m%d-%H%M%S')+'.jsonl')
    os.umask(0o077)
    try:
        with out.open('x') as f:
            def log(**kw):
                print(json.dumps(kw),file=f,flush=True)
            log(model_sha256=hashes,cli_sha256=digest(cli),threads=2,context=1024,max_tokens=48)
            print('Results:',out,flush=True)
            times=[[],[]]
            try:
                for i,(task,prompt,expected) in enumerate(TASKS):
                    for k in (i%2,1-i%2):
                        free=snapshot(thermal)
                        if free<models[k].stat().st_size//1048576+1280:
                            raise RuntimeError('insufficient memory margin for '+str(k))
                        cmd=[cli,'-m',str(models[k]),'-c','1024','-t','2','-ngl','0','-n','48',
                             '--temp','0','--seed','42','--single-turn','-p',prompt+' /no_think']
                        if '--reasoning ' in helptext: cmd+=['--reasoning','off']
                        result=measure(cmd,thermal)
                        times[k].append(result['seconds'])
                        log(task=task,model=['0.6B','4B'][k],expected=expected,**result)
                        print(task,k,result['seconds'],'s',flush=True)
                        time.sleep(5)
                log(completed=True,median_seconds=[statistics.median(t) for t in times])
            except BaseException as e:
                log(completed=False,stop=str(e))
                raise
    finally: thermal.close()
if __name__=='__main__': main()
