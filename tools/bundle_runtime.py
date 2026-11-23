"""Bundle project modules for the Allplan installer; dependencies use requirements.in."""
from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
target=root/'allplan/PythonPartsScripts/rn_deckenbewehrung'
target.mkdir(exist_ok=True)
for source in (root/'src/rn_deckenbewehrung').glob('*.py'):
    shutil.copyfile(source,target/source.name)
