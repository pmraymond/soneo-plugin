"""Build the two release assets from an explicit list of files with Python 3."""
from hashlib import sha256
from pathlib import Path
import json
import re
from struct import unpack
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

root = Path(__file__).resolve().parents[1]
plugin = root / 'plugins' / 'soneo-projects'
dist = root / 'dist'
skill = 'skills/import-markdown/SKILL.md'
paths = ['plugin.json', 'mcp.json', skill, 'assets/icon.png', 'assets/logo.png']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_file(path):
    require(path.is_file() and path.resolve() == path, f'Invalid path: {path.name}')
    data = path.read_bytes()
    require(not re.search(rb'sn[abdm]_[\w-]{43}|-----BEGIN [^-\n]*PRIVATE KEY|(?:gh[pousr]_|github_pat_)[\w-]{20,}', data), 'Potential credential detected')
    return data


files = {name: read_file(plugin / name) for name in paths}
marketplace = json.loads(read_file(root / '.agents/plugins/marketplace.json'))
manifest = json.loads(files['plugin.json'])
version = manifest['version']
require(re.fullmatch(r'\d+\.\d+\.\d+', version), 'Invalid version')
interface = manifest['extensions']['com.openai']['interface']
for field in ('logo', 'logoDark', 'composerIcon', 'composerIconDark'):
    ref = interface[field]
    require(ref.startswith('./assets/'), f'Unexpected {field} path')
    icon = files[ref[2:]]
    require(icon.startswith(b'\x89PNG\r\n\x1a\n') and len(icon) <= 5 * 1024 * 1024, 'Invalid PNG')
    width, height = unpack('>II', icon[16:24])
    require(48 <= width == height <= 4096, 'Invalid icon size')
entry, = marketplace['plugins']
require(entry['name'] == manifest['name'] == plugin.name, 'Plugin name mismatch')
require(entry['source'] == {'source': 'local', 'path': './plugins/' + plugin.name}, 'Unexpected plugin source')
require(json.loads(files['mcp.json'])['mcpServers'] == {'soneo': {
    'type': 'streamable-http', 'url': 'https://api.terava.cn/soneo/mcp',
    'extensions': {'com.openai': {'auth': {'type': 'api_key', 'headerScheme': 'bearer'}}}
}}, 'Unexpected server or embedded credential')
body = files[skill].decode('utf-8')
require(body.startswith('---\nname: import-markdown\n'), 'Invalid skill metadata')
for tool in ('soneo_list_projects', 'soneo_create_project', 'soneo_import_markdown'):
    require(tool in body, f'Skill missing {tool}')
dist.mkdir(exist_ok=True)
checksums = []


def archive(name, members):
    output = dist / f'{name}-v{version}.zip'
    with ZipFile(output, 'w') as z:
        for filename, content in members.items():
            info = ZipInfo(filename, (2026, 12, 26, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            z.writestr(info, content, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as z:
        require(not z.testzip() and z.namelist() == list(members), 'Bad archive')
        require(all(z.read(k) == v for k, v in members.items()), 'Content mismatch')
    checksums.append(sha256(output.read_bytes()).hexdigest() + '  ' + output.name)


archive('Soneo-ChatGPT', files)
archive('Soneo-Skill', {'SKILL.md': files[skill]})
(dist / 'SHA256SUMS').write_text('\n'.join(checksums) + '\n', encoding='ascii')
print(*checksums, sep='\n')
