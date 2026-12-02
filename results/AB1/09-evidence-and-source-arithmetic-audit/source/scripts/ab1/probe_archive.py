"""Read only first 1 MiB of original TwoRoom archive to inspect tar size."""
import hashlib,json,os,time,urllib.request
from pathlib import Path
import zstandard as zstd

out=Path(os.environ['IEC_AB1_RUN_DIR'])
url='https://huggingface.co/datasets/quentinll/lewm-tworooms/resolve/6903a2de048b13819d812da0b4dd661290bc01e4/tworoom.tar.zst'
req=urllib.request.Request(url,headers={'Range':'bytes=0-1048575','User-Agent':'InformationEfficientControl-AB1'})
with urllib.request.urlopen(req,timeout=45) as response:
    payload=response.read(1048576)
    metadata={'url':url,'status':response.status,'content_range':response.headers.get('Content-Range'),'bytes_read':len(payload),'sha256':hashlib.sha256(payload).hexdigest()}
(out/'archive-prefix.zst').write_bytes(payload)
stream=zstd.ZstdDecompressor().stream_reader(payload)
header=stream.read(4096)
(out/'decompressed-prefix.bin').write_bytes(header)
metadata['zstd_frame_parameters']={'content_size':zstd.get_frame_parameters(payload).content_size,'window_size':zstd.get_frame_parameters(payload).window_size}
metadata['tar_header_hex']=header[:512].hex()
metadata['header_text']=repr(header[:200])
(out/'probe.json').write_text(json.dumps(metadata,indent=2)+'\n')
print(json.dumps(metadata,indent=2))
