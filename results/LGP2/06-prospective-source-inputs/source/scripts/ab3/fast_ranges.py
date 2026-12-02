"""Same verified range/cache contract, reusing a public CDN connection.

Transport-only change; no dataset transformations. A different byte range is
accepted only when Content-Range and length exactly match the request.
"""
import io
import json
from pathlib import Path
import shutil
import time
import requests

class SessionRangeFile(io.RawIOBase):
    def __init__(self,url,size,cache,cap):
        self.url=url;self.size=size;self.pos=0;self.cache=Path(cache)
        self.cache.mkdir(parents=True,exist_ok=True);self.block=262144
        self.cap=cap;self.transferred=0;self.requests=[];self.session=requests.Session();self.cdn=None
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
            if p.exists():data=p.read_bytes()
            else:
                assert self.transferred+end-start+1<=self.cap,'Transfer cap'
                assert shutil.disk_usage(self.cache).free>=5*1024**3+(end-start+1),'Storage reserve'
                for attempt in range(3):
                    url=self.cdn or self.url+f'?ab3_range={start}'
                    t=time.monotonic()
                    try:
                        r=self.session.get(url,headers={'Range':f'bytes={start}-{end}'},timeout=40)
                        assert r.status_code==206 and r.headers.get('Content-Range')==f'bytes {start}-{end}/{self.size}'
                        data=r.content;assert len(data)==end-start+1
                        self.cdn=r.url
                        break
                    except Exception:
                        self.cdn=None
                        if attempt==2:raise
                p.write_bytes(data);self.transferred+=len(data)
                self.requests.append({'start':start,'end':end,'bytes':len(data),'wall_seconds':time.monotonic()-t,'attempt':attempt})
            off=self.pos-start;k=min(n,len(data)-off);parts.append(data[off:off+k]);self.pos+=k;n-=k
        return b''.join(parts)
