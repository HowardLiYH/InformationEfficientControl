"""Batch real HDF5 reads by retrying missing verified ranges; no synthetic bytes."""
from fast_ranges import SessionRangeFile
from prefetch import prefetch
import numpy as np

class MissingRange(OSError):pass

class BatchRangeFile(SessionRangeFile):
    def __init__(self,*a,**kw):super().__init__(*a,**kw);self.collect=False;self.missing=set()
    def read(self,n=-1):
        if self.collect:
            n=self.size-self.pos if n<0 else min(n,self.size-self.pos)
            blocks=range(self.pos//self.block*self.block,(self.pos+n-1)//self.block*self.block+1,self.block) if n else []
            absent={b for b in blocks if not (self.cache/f'{b:014d}.bin').exists()}
            if absent:self.missing.update(absent);raise MissingRange('verified bytes must be prefetched')
        return super().read(n)

def fetch_images(files,remotes,batch):
    output={};rounds=0
    try:
        while len(output)<len(batch):
            rounds+=1;assert rounds<50,'Unexpected HDF5 range retry depth'
            for r in remotes.values():r.collect=True;r.missing=set()
            for i,record in enumerate(batch):
                if i in output:continue
                try:output[i]=np.asarray(files[record['split']]['pixels'][record['mirror_row']])
                except OSError:
                    if not remotes[record['split']].missing:raise
            for r in remotes.values():r.collect=False;prefetch(r,r.missing)
        return np.asarray([output[i] for i in range(len(batch))]),rounds
    finally:
        for r in remotes.values():r.collect=False
