"""Execute the three notebooks in order from the repository root."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

for path in sorted(Path('notebooks').glob('*.ipynb')):
    print(f'Running {path}')
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=180, kernel_name='python3',
                   resources={'metadata': {'path': '.'}}).execute()
    nbformat.write(notebook, path)
