"""Bounded read-only HTTP range file for HDF5; verifies every Content-Range."""
import io,json,os,time,urllib.request
from pathlib import Path

class RangeFile(io.RawIOBase):
    def __init__(self,url,size,cache,cap=150_000_000):
        self.url=url;self.size=size;self.pos=0;self.cache=Path(cache);self.cache.mkdir(parents=True,exist_ok=True)
        self.block=262144;self.cap=cap;self.transferred=0;self.requests=[]
    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos
    def seek(self,offset,whence=0):
        self.pos=offset if whence==0 else self.pos+offset if whence==1 else self.size+offset
        return self.pos
    def readinto(self,b):
        data=self.read(len(b));b[:len(data)]=data;return len(data)
    def read(self,n=-1):
        if n<0:n=self.size-self.pos
        n=min(n,self.size-self.pos);parts=[]
        while n:
            start=self.pos//self.block*self.block;end=min(start+self.block,self.size)-1
            p=self.cache/f'{start:014d}.bin'
            if not p.exists():
                assert self.transferred+end-start+1<=self.cap,'Network transfer cap'
                url=self.url+f'?ab1_range={start}'
                for attempt in range(3):
                    try:
                        req=urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}','User-Agent':'InformationEfficientControl-AB1'})
                        t=time.monotonic()
                        with urllib.request.urlopen(req,timeout=40) as r:
                            assert r.status==206,(r.status,'range unsupported')
                            assert r.headers['Content-Range']==f'bytes {start}-{end}/{self.size}',r.headers['Content-Range']
                            data=r.read(end-start+2);assert len(data)==end-start+1
                        break
                    except Exception:
                        if attempt==2:raise
                p.write_bytes(data);self.transferred+=len(data)
                self.requests.append({'start':start,'end':end,'bytes':len(data),'wall_seconds':time.monotonic()-t})
                (self.cache/'requests.json').write_text(json.dumps(self.requests,indent=2)+'\n')
            else:data=p.read_bytes()
            off=self.pos-start;k=min(n,len(data)-off);parts.append(data[off:off+k]);self.pos+=k;n-=k
        return b''.join(parts)

def open_split(split):
    root=Path(__file__).resolve().parents[2]
    rev=json.loads((root/'results/AB1/access/nfwm-info.json').read_text())['sha']
    tree=json.loads((root/'results/AB1/access/nfwm-tree.txt').read_text())
    name=f'datasets/tworooms/{split}.h5';entry=next(x for x in tree if x['path']==name)
    return RangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',entry['size'],root/f'cache/AB1/ranges-{split}')
