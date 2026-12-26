"""Build the public, undeployed Site template without local identity or secrets."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
import re

root = Path(__file__).resolve().parents[1]
site = root / 'sites'
files = ('README.md', '.gitignore', 'hosting.template.json', 'worker/index.mjs',
         'worker/icon.png', 'scripts/build.mjs', 'scripts/test.mjs')
if json.loads((site / 'hosting.template.json').read_text()) != {'capabilities': ['mcp']}:
    raise ValueError('Unexpected configuration')
dist = root / 'dist'
dist.mkdir(exist_ok=True)
out = dist / 'Soneo-Sites-v1.1.0.zip'
with ZipFile(out, 'w') as archive:
    for name in files:
        path = site / name
        data = path.read_bytes()
        if path.resolve() != path or re.search(rb'appgprj_[a-z0-9]{8}|sn[abmds]_[\w-]{43}|PRIVATE KEY|SONEO_BRIDGE_TOKEN|/Users/|[0-9a-f]{64}', data):
            raise ValueError('Review ' + name)
        info = ZipInfo(name, (2026,12,26,0,0,0))
        info.external_attr = 0o100644 << 16
        archive.writestr(info, data, compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    assert not archive.testzip() and tuple(archive.namelist()) == files
digest = sha256(out.read_bytes()).hexdigest()
(dist / 'SITES-SHA256SUMS').write_text(f'{digest}  {out.name}\n')
print(digest, out.name)
