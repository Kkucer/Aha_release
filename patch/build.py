"""Build a separate, locally signed Mac app from the pinned official archive."""

import argparse
import hashlib
from pathlib import Path
import py_compile
import subprocess
import sys
import tempfile
from urllib.request import urlretrieve

HERE = Path(__file__).resolve().parent
ARCHIVE = 'Aha-Reminders-3.2.9-macOS-Apple-Silicon.zip'
URL = f'https://github.com/zMr2010/Aha_release/releases/download/v3.2.9/{ARCHIVE}'
SHA256 = '304be705a726e760cad62f9fb531cb99aaa0d3a0956c90d901529d6f190cb65d'


def build(archive, output):
    if sys.platform != 'darwin' or sys.version_info[:2] != (3, 12) or sys.implementation.name != 'cpython':
        raise SystemExit('请在 macOS 使用 CPython 3.12 构建。')
    if output.suffix != '.app' or output.exists() or output.is_symlink():
        raise SystemExit(f'请指定一个不存在的 .app 路径：{output}')
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        if not archive:
            archive = Path(tmp) / ARCHIVE
            urlretrieve(URL, archive)
        with archive.open('rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != SHA256:
                raise SystemExit(f'安装包校验失败，需要官方 {ARCHIVE}')
        subprocess.run(['ditto', '-x', '-k', archive, tmp], check=True)
        app = Path(tmp) / '阿哈提醒.app'
        modules = app / 'Contents/Resources/app/aha'
        (modules / 'reminder_judgment.pyc').rename(modules / '_judgment_v329.pyc')
        for name in ('feishu_actions', 'reminder_judgment'):
            py_compile.compile(
                str(HERE / f'{name}.py'), cfile=str(modules / f'{name}.pyc'),
                dfile=f'aha/{name}.py', doraise=True,
            )
        subprocess.run(['codesign', '--force', '--sign', '-', '--timestamp=none', app], check=True)
        subprocess.run(['codesign', '--verify', '--deep', '--strict', app], check=True)
        subprocess.run([sys.executable, '-I', '-B', HERE / 'test_review.py', app], check=True)
        app.rename(output)
    print(f'已生成：{output.absolute()}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='本地官方 Apple Silicon ZIP，默认从 GitHub 下载')
    parser.add_argument('--output', type=Path, default=Path('阿哈提醒-飞书待办修正版.app'))
    args = parser.parse_args()
    build(args.archive, args.output)
