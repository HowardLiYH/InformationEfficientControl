"""Bounded asynchronous I/O only: one process/event loop, no model workers."""
import asyncio
import hashlib
import shutil
import time
import aiohttp

async def _fetch(remote,starts):
    missing=[b for b in sorted(starts) if not (remote.cache/f'{b:014d}.bin').exists()]
    if not missing:return
    size=sum(min(remote.block,remote.size-b) for b in missing)
    assert remote.transferred+size<=remote.cap
    assert shutil.disk_usage(remote.cache).free>=5*1024**3+size
    # Obtain/validate the public CDN URL through the same verified reader.
    if remote.cdn is None:
        position=remote.pos;remote.seek(missing.pop(0));remote.read(1);remote.seek(position)
    connector=aiohttp.TCPConnector(limit=16)
    async with aiohttp.ClientSession(connector=connector,timeout=aiohttp.ClientTimeout(total=60)) as session:
        async def one(start):
            end=min(start+remote.block,remote.size)-1;began=time.monotonic()
            for attempt in range(3):
                try:
                    async with session.get(remote.cdn,headers={'Range':f'bytes={start}-{end}'}) as response:
                        assert response.status==206 and response.headers.get('Content-Range')==f'bytes {start}-{end}/{remote.size}'
                        data=await response.read();assert len(data)==end-start+1
                    break
                except Exception:
                    if attempt==2:raise
            path=remote.cache/f'{start:014d}.bin'
            path.write_bytes(data);remote.transferred+=len(data)
            remote.requests.append({'start':start,'end':end,'bytes':len(data),'wall_seconds':time.monotonic()-began,
                                    'attempt':attempt,'async_io_only':True,'connection_limit':16,'sha256':hashlib.sha256(data).hexdigest()})
        await asyncio.gather(*(one(b) for b in missing))

def prefetch(remote,starts):
    asyncio.run(_fetch(remote,starts))
