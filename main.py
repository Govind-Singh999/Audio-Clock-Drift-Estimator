"""Estimate endpoint clock drift in parts per million and timestamp offset from paired synthetic audio clock samples."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

def analyze(p):
    fields(p,'samples'); a=[]
    for r in rows(p['samples']):
        fields(r,'reference_ms device_ms'); a.append((integer(r['reference_ms']),integer(r['device_ms'])))
    require(len(a)>=2 and all(x[0]<y[0] and x[1]<y[1] for x,y in zip(a,a[1:])))
    ref=a[-1][0]-a[0][0]; dev=a[-1][1]-a[0][1]; offsets=[d-r for r,d in a]
    return {'samples':len(a),'drift_ppm':(dev-ref)*1_000_000/ref,'start_offset_ms':offsets[0],'end_offset_ms':offsets[-1],'offset_range_ms':max(offsets)-min(offsets)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
