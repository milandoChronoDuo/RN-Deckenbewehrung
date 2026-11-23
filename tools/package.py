"""Build an Allplan 2026 USR .allep using the documented root layout."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import subprocess,sys
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'tools/bundle_runtime.py')],check=True)
dist=root/'dist';dist.mkdir(exist_ok=True)
output=dist/'RN-Deckenbewehrung-0.4.1.allep'
with ZipFile(output,'w',ZIP_DEFLATED) as archive:
    for path in sorted((root/'allplan').rglob('*')):
        if path.is_file() and '__pycache__' not in path.parts:
            archive.write(path,path.relative_to(root/'allplan'))
print(output)
